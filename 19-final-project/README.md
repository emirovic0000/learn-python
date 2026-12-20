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
Use Python 3.9 or later. No external dependencies are required. From the repository root run:

    cd 19-final-project
    python3 main.py

Choose 1 to enter cents, 2 to display the total, or 0 to quit. For example, enter 1, 100, 1, 250, 2, 0 on successive lines. A new register shows 350 cents.

## Storage format
The working directory contains expenses.txt, a UTF-8 file with one positive integer per line. A missing file starts a new register. Back up damaged data before repairing it. The program stops on invalid stored amounts. Data and temporary files are ignored by Git.

## Tests and observed results
From 19-final-project run:

    python3 test_main.py
    python3 test_storage.py

Both tests use temporary directories. The first printed OK and the second printed 400 for 100 + 250 + 50.

| Manual check | Observed result |
| --- | --- |
| Add 100 and 250, quit and reopen | Total 350 |
| Choose 9 | Unknown option, then menu |
| Enter abc, 0 and -5 in an empty test directory | Invalid amount for each |
| Then add 250 and reopen | Total 250 both times |
| Start with a file containing broken | Warning, original content unchanged |

## Limitations
Single user and one currency. No dates, editing, concurrent writes or encryption. Each save rewrites the register. Use a disposable folder for manual tests.

## History
- [P01: Requirements and project plan](https://github.com/emirovic0000/learn-python/commit/5b3bc35d7cab752582e894b2f12f342592a85171)
- [P02: Functions, a list and a menu](https://github.com/emirovic0000/learn-python/commit/41835af453416509202afd045147a3ef6972ca37)
- [P03: Persistent data](https://github.com/emirovic0000/learn-python/commit/3870e577af97d78c2bb77ecf7ff3df6930a1a2cc)
- [P04: Validation and error handling](https://github.com/emirovic0000/learn-python/commit/1dc644db7d6390d16b567ec2bbdb71b2fad4fb9c)
- [P05: The integrated project and tests](https://github.com/emirovic0000/learn-python/commit/897c292ad3cc37cdaf7ee04ddc3c6442c86dc2c3)
- [P06 and complete README history](https://github.com/emirovic0000/learn-python/commits/main/19-final-project/README.md)
