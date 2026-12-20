with open("result.txt", "w", encoding="utf-8") as file:
    file.write("Result: 15\n")
with open("result.txt", encoding="utf-8") as file:
    print(file.read().strip())
