def find(a, target):
    left, right = 0, len(a) - 1
    while left <= right:
        middle = (left + right) // 2
        if a[middle] == target:
            return middle
        if a[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


print(find([1, 3, 5, 7, 9], 6))
