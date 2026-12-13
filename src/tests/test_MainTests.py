import pytest
import subprocess
import sys
from toolkit.calculator import calculation
from toolkit.converter import convertation
from toolkit.errors import CalcError, ConvertError


# Calc tests "Good"

def test_calc1():
    assert calculation("2 + 3 * 4") == 14


def test_calc2():
    assert calculation("-5 + 3") == -2


def test_calc3():
    assert calculation("10 // 3") == 3


def test_calc4():
    assert calculation("10 % 3") == 1

# Calc tests "Bad"

def test_CalcEmpty():
    with pytest.raises(CalcError):
        calculation("")

def test_CalcBy0():
    with pytest.raises(CalcError):
        calculation("10 / 0")

def test_CalcInvalid():
    with pytest.raises(CalcError):
        calculation("2 + a")

# Converter tests "Good"

def test_converter1():
    assert convertation(5, "km", "m") == 5000.0


def test_converter2():
    assert convertation(2, "kg", "g") == 2000.0


def test_converter3():
    assert convertation(0, "c", "f") == pytest.approx(32.0)

# Converter tests "Bad"

def test_unknown_unit():
    with pytest.raises(ConvertError):
        convertation(10, "abc", "m")


def test_incompatible_units():
    with pytest.raises(ConvertError):
        convertation(10, "kg", "km")


# CLI tests

def test_calc_cli():
    result = subprocess.run(
        [sys.executable, "-m", "toolkit", "calc", "2 + 3 * 4"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert result.stdout.strip() == "14"


def test_convert_cli():
    result = subprocess.run(
        [
            sys.executable, "-m", "toolkit", "convert",
            "5", "--from", "km", "--to", "m"
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert result.stdout.strip() == "5000.0"
