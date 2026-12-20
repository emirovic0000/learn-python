def average(a, b):
    # Division runs before addition: 4 + 6 / 2 gives 7.0.
    # Parentheses make Python add both numbers before dividing.
    return (a + b) / 2


print(average(4, 6))
