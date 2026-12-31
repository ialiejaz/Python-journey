# Money calculations

def calculate_order_subtotal(order, products):
    if not isinstance(order, dict) or not isinstance(order.get("items"), (list, tuple)):
        raise ValueError("Order must be a dict with an 'items' list.")

    subtotal = 0
    for item in order["items"]:
        if not isinstance(item, dict):
            raise ValueError("Each order item must be a dict.")
        product_id = item.get("product_id")
        quantity = item.get("quantity")
        try:
            product = products[product_id]
        except TypeError as exc:
            raise ValueError(f"Invalid product ID: {product_id}") from exc
        except KeyError as exc:
            raise KeyError(f"Unknown product: {product_id}") from exc

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        subtotal += product["price"] * quantity
    return round(subtotal, 2)


def calculate_discount(subtotal):
    if subtotal <= 0:
        return 0.0
    if subtotal >= 1000:
        discount = 0.15
    elif subtotal >= 500:
        discount = 0.10
    elif subtotal >= 200:
        discount = 0.05
    else:
        discount = 0.0
    return round(subtotal * discount, 2)


def calculate_shipping(subtotal):
    if subtotal <= 0:
        return 0
    if subtotal >= 500:
        return 0
    else:
        return 20
