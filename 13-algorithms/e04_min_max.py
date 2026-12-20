numbers = [-5, -2, -8]
maximum = numbers[0]
for n in numbers[1:]:
    if n > maximum:
        maximum = n
print(maximum)
