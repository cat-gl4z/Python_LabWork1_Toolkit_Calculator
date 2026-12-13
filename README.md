
# Toolkit

A small Python command-line utility with two main features: a calculator and a unit converter.

The project was made as a part of a university work.

## Features

### Calculator
- Basic mathematical operations: `+`, `-`, `*`, `/`
- Integer and decimal numbers
- Support for negative numbers
- Operator precedence
- Floor division (`//`) and modulo (`%`)
- Calculation history saved in `logs.json`

### Unit Converter
- Length conversion: `mm`, `cm`, `m`, `km`
- Mass conversion: `g`, `kg`
- Temperature conversion: `c`, `f`, `k`
- Case-insensitive unit names
- Checks for invalid values and incompatible units

## Installation

Clone the repository:

```powershell
git clone <repository-url>
cd <project-folder>
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project:

```powershell
py -m pip install -e .
```
---

---
## Usage

### General help

```powershell
python -m toolkit --help
```


---
### Calculator

```powershell
python -m toolkit calc "2 + 3 * 4"
```

Output: 14

---
### Unit Converter

Convert kilometers to meters:

```powershell
python -m toolkit convert 5 --from km --to m
```

Output: 5000.0

---

Convert Celsius to Fahrenheit:

```powershell
python -m toolkit convert 25 --from c --to f
```

Output: 77.0

---

## Technologies

- Python
- argparse
- Decimal
- JSON
- pytest
