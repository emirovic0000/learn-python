try:
    a = float(input())
    b = float(input())
    print(a / b)
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Do not divide by zero")
