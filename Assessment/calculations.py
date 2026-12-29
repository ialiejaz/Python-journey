# Money calculations

def calculate_order_subtotal(order,products):
    subtotal = 0
    for item in order["items"]:
        product = products[item["product_id"]]
        subtotal += product["price"] * item["quantity"]
    return subtotal


def calculate_discount(subtotal):
    if subtotal >= 1000:
        discount = 0.15
    elif subtotal >= 500:
        discount = 0.10
    elif subtotal >= 200:
        discount = 0.05
    else:
        discount = 0.0
    return subtotal * discount


def calculate_shipping(subtotal):
    if subtotal >= 500:
        return 0
    else:
        return 20
