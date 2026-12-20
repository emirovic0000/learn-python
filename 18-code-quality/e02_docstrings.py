def gross(net):
    """Return the gross price including 23% VAT."""
    # The exercise assumes a fixed VAT rate of 23% for every price.
    return net * 1.23


print(gross(100))
