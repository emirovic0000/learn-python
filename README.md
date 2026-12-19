# learn-python

This repository contains Python exercises and a final project, a calculator that runs in the terminal.

## How to run

From the repository root, run the following command with Python 3.

```bash
python3 06-final-project/main.py
```

Choose an option and press Enter. For options 1–4, enter two numbers on separate lines. Enter 0 at the menu to quit.

## Features

- Choose 1 to add, 2 to subtract, 3 to multiply or 4 to divide.
- Perform several calculations in one session. The menu returns after each result.
- Division by zero and unknown menu options display a message and return to the menu.

## Limitations

Enter valid numbers using a decimal point, such as `2.5`. A blank or nonnumeric operand stops the program. Floating-point results may include rounding errors.

## Tests

Start a new session for each row. Enter each comma-separated value on its own line. The final 0 exits the program.

| Case | Input sequence | Expected output |
| --- | --- | --- |
| Addition | 1, 2, 3, 0 | Result: 5.0 |
| Subtraction | 2, 2, 5, 0 | Result: -3.0 |
| Multiplication | 3, 4, 2.5, 0 | Result: 10.0 |
| Division | 4, 9, 2, 0 | Result: 4.5 |
| Division by zero | 4, 1, 0, 0 | Cannot divide by zero, then the menu |
| Unknown option | 7, 0 | Unknown option, then the menu |
| Two calculations | 1, 2, 3, 3, 4, 2.5, 0 | Result: 5.0 followed by Result: 10.0 |
| Immediate exit | 0 | Goodbye! |
