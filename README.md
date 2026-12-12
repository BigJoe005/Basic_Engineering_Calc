# Basic Engineering Calculator

A Python program that calculates voltage, resistance, current, electrical power and the area of a rectangle.

Built as my Week 0 project while working through CS50P.

## What the code does

You choose what you want to calculate, enter the values, and the program returns the answer.

| Letter | Calculates | Formula |
|---|---|---|
| V | Voltage | V = I × R |
| I | Current | I = V / R |
| R | Resistance | R = V / I |
| P | Electrical power | P = V × I |
| A | Area of a rectangle | length × breadth |

## Versions

- `Basic_Engineering_Calc.py`: my original version, written on my own
- `basic_Engineering_calc_claude_version.py`: improved version after a code review with Claude

## What went wrong in the first version

- The `except` block didn't stop the code that came after it, so error catching wasn't effective. The program still crashed after invalid input.
- There was no check for division by zero when calculating current or resistance.
- The functions were nested inside one another.
- Calculation, input and printing were mixed together, so the functions couldn't be reused or tested.
- The same input code was repeated several times.
- Naming was inconsistent.

## What changed in the improved version

- A `get_float()` function keeps asking until the user enters a valid number.
- The calculation functions only calculate and return values.
- `raise ValueError` reports impossible values, such as zero resistance.
- A `match` statement handles the menu choices.
- The code is split into a `main()` function and separate calculation functions.

## What I learnt

- How to use `match` instead of a long chain of `if/elif` statements
- How to catch errors effectively with `try` and `except`, and how to use `raise` to report invalid values
- Why functions should return values instead of printing them
- That `except` doesn't stop the code after it, so I need to handle the error properly

## How to run it

```
python basic_Engineering_calc_claude_version.py
```

Once the program starts, it asks what you want to calculate. Enter your choice, then the values, and it prints the answer.

Example:

```
Solve for: V(oltage), I(current), R(esistance), P(ower), A(rea): V
Current: 2
Resistance: 5
Voltage: 10.00 V
```

## Note

The improved version was written with feedback from Claude, an AI assistant. I went through each change and can explain it.

## Next steps

- Move the calculations into their own module
- Add tests with pytest
- Add type hints and docstrings
