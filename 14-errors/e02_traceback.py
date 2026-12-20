def read_value():
    # int("abc") raised ValueError because the text was not an integer.
    return int("42")


print(read_value())
