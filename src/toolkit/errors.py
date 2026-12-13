class MainError(Exception):
    """"Basic Error"""


class CalcError(MainError):
    """Calculation module Error"""


class ConvertError(MainError):
    """Converter module Error"""
