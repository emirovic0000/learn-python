with open("data/numbers.txt", encoding="utf-8") as file:
    print(sum(int(line) for line in file))
