# Expense register

## Purpose of the program
Track expenses in positive whole cents without floating-point rounding.

## Requirements and acceptance criteria
- Start at zero. Add 100 and 250 and display a total of 350 cents.
- Return to the menu after each action until the user quits.
- Preserve the total across restarts. A missing file means an empty register.
- Reject blank, nonnumeric, zero and negative entries without changing the total.
- Explain an unknown choice and keep running. Never replace unreadable data.

## Increment plan
| Commit | Deliverable | Check |
| --- | --- | --- |
| P01 | Requirements and plan | Review the criteria above |
| P02 | Menu and list | Add two amounts and check the sum |
| P03 | File storage | Quit and reopen the register |
| P04 | Validation | Reject invalid amounts and recover |
| P05 | Integrated app and tests | Run tests in temporary directories |
| P06 | Handover | Verify the documented commands from a clean copy |

## How to run
From 19-final-project run `python3 main.py` once P02 is available.

## Tests
Use synthetic amounts only. Compare expected and actual totals after each change.
