def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return [int(line) for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


def total(expenses):
    return sum(expenses)


def main():
    expenses = load("expenses.txt")
    while True:
        choice = input("1 add, 2 total, 0 exit: ")
        if choice == "0":
            break
        if choice == "1":
            expenses.append(int(input("Cents: ")))
            save("expenses.txt", expenses)
        elif choice == "2":
            print(total(expenses))


if __name__ == "__main__":
    main()
