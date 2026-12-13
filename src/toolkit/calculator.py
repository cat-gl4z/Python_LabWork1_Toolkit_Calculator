import re
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext
from fractions import Fraction
from .errors import CalcError

digits = r"\d(?:_?\d)*"
number = rf"(?:{digits}(?:\.(?:{digits})?)?|\.(?:{digits}))(?:[eE][+-]?{digits})?" # All three lines use regular expressions for future tokenization and calculation
FullToken = re.compile(rf"\s*(?:(?P<number>{number})|(?P<operator>//|[+\-*/%]))")

def tokenization(expression):
    
    tokens = []
    pos = 0
    
    if type(expression) != str or expression.strip() == "":
        raise CalcError("ERROR: Empty input")

    while pos < len(expression):

        if expression[pos:].isspace():
            break

        match = FullToken.match(expression, pos)

        if not match:
            WrongChar = expression[pos]
            raise CalcError(f"ERROR: Unknown character: {WrongChar!r}.")

        if match.lastgroup == "number":
            tokens.append(("number", match.group("number")))
        else:
            tokens.append(("operator", match.group("operator")))

        pos = match.end()

    return tokens


def validation(tokens):
    
    valid = []
    i = 0
    next = True

    while i < len(tokens):
        if next:
            sign = 1
            while i < len(tokens) and tokens[i][0] == "operator" and tokens[i][1] in ("+", "-"):
                if tokens[i][1] == "-":
                    sign *= -1
                i += 1

            if i >= len(tokens) or tokens[i][0] != "number":
                raise CalcError("ERROR: Missing number or two numbers/operators in a row ")

            number_check = tokens[i][1]

            try:
                number = Decimal(number_check.replace("_", ""))
            except InvalidOperation as err:
                raise CalcError(f"ERROR: Incorrect character for number: {number_check}.") from err

            if not number.is_finite():
                raise CalcError("ERROR: Not finite number")

            if sign == 1:
                valid.append(("number", number))
            else:
                valid.append(("number", -number))
            i += 1
            next = False

        else:
            if tokens[i][0] != "operator":
                raise CalcError("ERROR: Missing operator")

            operator = tokens[i][1]
            valid.append(("operator", operator))
            i += 1
            next = True

    if next:
        raise CalcError("ERROR: Missing number")

    return valid


def RoundDivision(a, b):

    if b == 0:
        raise CalcError("ERROR: Division by 0")

    fraction = Fraction(a) / Fraction(b)
    return fraction.numerator // fraction.denominator


def solving(a, operator, b):
    if operator in ("/", "//", "%") and b == 0:
        raise CalcError("ERROR: Division by 0")

    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        return a / b
    if operator == "//":
        return Decimal(RoundDivision(a, b))
    if operator == "%":
        diff = RoundDivision(a, b)
        return a - Decimal(diff) * b

    raise CalcError(f"ERROR: Unknown operator: {operator}")


def calculation(expression):

    tokens = validation(tokenization(expression))

    with localcontext() as context:

        context.prec = 15
        context.rounding = ROUND_HALF_UP
        value = [tokens[0][1]]
        operators = []
        i = 1

        while i < len(tokens):

            operator = tokens[i][1]
            right = tokens[i + 1][1]

            if operator in ("*", "/", "//", "%"):
                value[-1] = solving(value[-1], operator, right)
            else:
                operators.append(operator)
                value.append(right)

            i += 2

        result = value[0]

        for operator, value in zip(operators, value[1:]):
            result = solving(result, operator, value)

        return result
