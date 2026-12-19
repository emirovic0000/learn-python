counts = {}
for char in "baba":
    counts[char] = counts.get(char, 0) + 1
print(counts)
