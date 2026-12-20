def find(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


target = int(input())
print(find([4, 8, 2], target))
