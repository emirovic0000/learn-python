def area(a, b):
    return a * b


cases = [(2, 5, 10), (0, 5, 0)]
for a, b, expected in cases:
    assert area(a, b) == expected
print(area(2, 5), area(0, 5))
