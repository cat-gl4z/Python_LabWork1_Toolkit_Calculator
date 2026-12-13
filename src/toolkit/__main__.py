
import argparse
import sys
from .calculator import calculation
from .converter import convertation
from .errors import MainError
from .logging import logs
from .logging import path


# Basic setup for the console interface usage
def console_setup() -> argparse.ArgumentParser:
    # Creating main parser with program name and short description
    console = argparse.ArgumentParser(
        prog="toolkit",
        description="Calls for modules: [calc / convert]. All operations' logs end up in logs.json file"
    )

    # Adding subcommands, user must choose one of them
    commands = console.add_subparsers(dest="command", required=True)

    # Calculator command and its arguments
    calc_console = commands.add_parser("calc", help="Calculation of a mathematical expression")

    # Expression is optional here, so empty input can be handled by calculator itself
    calc_console.add_argument("expression", help="Expression in quotations. Accepts +,-,*,/,// and  digits 0-9. Works with -- too", nargs="?", default="")

    # Converter command
    convert_console = commands.add_parser("convert", help="Unit converter. Takes in value and from which to what unit to convert")

    # Value that user wants to convert
    convert_console.add_argument("value", help="Original value that must be converted. Either decimal or int")

    # These arguments tell us from which unit and to which unit we need to convert
    # dest is used to give arguments more convenient names inside the program
    convert_console.add_argument("--from", dest="from_unit", required=True, help="Unit to be converten into another")
    convert_console.add_argument("--to", dest="to_unit", required=True, help="Another unit to be converten into :3")

    # Returning parser so main() can use it later
    return console



def main(argv = None): # Main function, it takes arguments and runs the needed module
    # Setting up parser with all commands and arguments
    parser = console_setup()

    # If arguments were not passed directly, get them from command line
    if argv is None:
        argv = sys.argv[1:]

    # Checking if calculator expression starts with a minus sign
    # Without "--", argparse can think that expression is an option
    # Help commands are skipped because argparse handles them by itself
    if (
            len(argv) >= 2
            and argv[0] == "calc"
            and argv[1] != "--"
            and argv[1] not in ("-h", "--help")
    ):
        argv = [argv[0], "--", *argv[1:]]  # Adding "--" before expression to avoid problems with argparse

    # Parsing arguments and getting all needed values
    args = parser.parse_args(argv)

    try: # Trying to run the selected command

        # If user picked calculator, calculate expression and save it to history
        if args.command == "calc":
            result = calculation(args.expression) # Getting result from calculator
            logs(args.expression, str(result), path) # Saving expression and result in logs.json
            print(result) # Showing result in console

        # If converter was picked, convert the value using selected units
        elif args.command == "convert":
            result = convertation(args.value, args.from_unit, args.to_unit)
            print(result) # Showing converted value

        # Return 0 means that everything was completed without errors
        return 0

    except MainError as exc: # Catching errors from our own modules
        print(f"{exc}", file=sys.stderr) # Printing error message to error output
        return 2 # Returning error code

    except OSError as exc: # Catching system errors, for example problems with files
        print(f"{exc}", file=sys.stderr)
        return 2 # Returning error code

if __name__ == "__main__": # Checking if this file was started directly
    raise SystemExit(main()) # Starting main function and exiting with its return code
