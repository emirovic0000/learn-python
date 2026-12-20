with open("notes.txt", encoding="utf-8") as file:
    print(len(file.read().splitlines()))
