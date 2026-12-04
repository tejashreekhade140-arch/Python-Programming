
def calculate_discount(price):

    if price >= 2000:
        return price * 0.20

    elif price >= 1000:
        return price * 0.10

    else:
        return price * 0.05
