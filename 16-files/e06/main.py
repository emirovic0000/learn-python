import csv

with open("points.csv", encoding="utf-8", newline="") as file:
    rows = csv.DictReader(file)
    print(sum(int(row["points"]) for row in rows))
