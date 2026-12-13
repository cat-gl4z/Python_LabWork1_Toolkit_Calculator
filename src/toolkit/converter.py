import math
from .errors import ConvertError


units = {
    "mm": ("length", 0.001),
    "cm": ("length", 0.01),
    "m": ("length", 1),
    "km": ("length", 1000),
    "g": ("mass", 1),
    "kg": ("mass", 1000)
}


def ToKelv(value, unit):

    if unit == "c":
        return value + 273.15
    if unit == "f":
        return (value - 32) * 5 / 9 + 273.15
    if unit == "k":
        return value

    raise ConvertError(f"ERROR: Incorrect unit: {unit}")

def FromKelv(value, unit):

    if unit == "c":
        return value - 273.15
    if unit == "f":
        return (value - 273.15) * 9 / 5 + 32
    if unit == "k":
        return value

    raise ConvertError(f"ERROR: Incorrect unit: {unit}")

def convertation(value, from_unit, to_unit):

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()


    if from_unit not in units and from_unit not in ("c", "f", "k"):
        raise ConvertError(f"ERROR: Unknown unit: {from_unit}")

    if to_unit not in units and to_unit not in ("c", "f", "k"):
        raise ConvertError(f"ERROR: Unknown unit: {to_unit}")


    try:
        value = float(value)
    except (ValueError, TypeError):
        raise ConvertError("ERROR: Invalid number")

    if not math.isfinite(value):
        raise ConvertError("ERROR: Not finite number")


    temperature_units = ("c", "f", "k")

    if from_unit in temperature_units and to_unit not in temperature_units:
        raise ConvertError("ERROR: Incompatible units")

    if to_unit in temperature_units and from_unit not in temperature_units:
        raise ConvertError("ERROR: Incompatible units")


    if from_unit in temperature_units:

        kelvin = ToKelv(value, from_unit)

        if kelvin < 0:
            raise ConvertError("ERROR: Below abs 0")

        result = FromKelv(kelvin, to_unit)

    else:

        from_group, from_factor = units[from_unit]
        to_group, to_factor = units[to_unit]

        if from_group != to_group:
            raise ConvertError("ERROR: Incompatible units")

        result = value * from_factor / to_factor

    if not math.isfinite(result):
        raise ConvertError("ERROR: Result is too large")

    return float(result)
