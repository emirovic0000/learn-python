def is_adult(age):
    return age >= 18


# The old age > 18 check excluded adults on their 18th birthday.
assert is_adult(18) is True, "threshold"
assert is_adult(17) is False, "below threshold"
print("OK")
