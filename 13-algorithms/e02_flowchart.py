def total(prices):
    return sum(prices)


# [2, 3] -> total -> <result > 10?>
#                       |-- Yes -> Over the limit
#                       |-- No  -> Within the limit
result = total([2, 3])
if result > 10:
    print("Over the limit")
else:
    print("Within the limit")
