import json

with open("data.json", "w", encoding="utf-8") as file:
    json.dump({"points": 9}, file)

with open("data.json", encoding="utf-8") as file:
    print(json.load(file)["points"])
