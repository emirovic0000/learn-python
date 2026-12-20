try:
    with open("missing.txt", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    text = ""
print(len(text))
