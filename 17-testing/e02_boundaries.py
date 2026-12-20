def status(age):
    if age < 0:
        return "Error"
    return "Adult" if age >= 18 else "Minor"


print(status(int(input())))
