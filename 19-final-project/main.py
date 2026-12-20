from pathlib import Path


def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value > 0 else None


def total(expenses):
    return sum(expenses)


def load(path):
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return []
    values = [amount(line) for line in lines if line.strip()]
    if None in values:
        raise ValueError("Invalid stored amount")
    return values


def save(path, expenses):
    path = Path(path)
    pending = path.with_suffix(".tmp")
    with pending.open("w", encoding="utf-8") as file:
        for value in expenses:
            file.write(f"{value}\n")
    pending.replace(path)


def main():
    path = Path("expenses.txt")
    try:
        expenses = load(path)
    except (ValueError, OSError):
        print("Cannot read expenses.txt. Check the file before retrying.")
        return
    while True:
        choice = input("1 add, 2 total, 0 exit: ").strip()
        if choice == "0":
            break
        if choice == "1":
            result = amount(input("Cents: "))
            if result is None:
                print("Invalid amount")
                continue
            expenses.append(result)
            try:
                save(path, expenses)
            except OSError:
                expenses.pop()
                print("Could not save expense")
        elif choice == "2":
            print(total(expenses))
        else:
            print("Unknown option")


if __name__ == "__main__":
    main()
