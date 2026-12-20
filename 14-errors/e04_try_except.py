try:
    n = int(input())
except ValueError:
    print("Enter a whole number")
else:
    print(n * n)
