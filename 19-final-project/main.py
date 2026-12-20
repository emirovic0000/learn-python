def total(expenses):
    return sum(expenses)


def main():
    expenses = []
    while True:
        choice = input("1 add, 2 total, 0 exit: ")
        if choice == "0":
            break
        if choice == "1":
            expenses.append(int(input("Cents: ")))
        elif choice == "2":
            print(total(expenses))


if __name__ == "__main__":
    main()
