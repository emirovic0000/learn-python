for row in range(1, 11):
    products = []
    for column in range(1, 11):
        products.append(row * column)
    print(*products)
