# Validate and process orders

from calculations import calculate_order_subtotal, calculate_discount, calculate_shipping


def validate_order(order,products):
    requested = {}

    if not order.get("items"):
        return False, "Order has no items!"

    if order.get("payment_status") not in ["paid", "pending"]:
        return False, "Payment Error!"

    for item in order["items"]:
        product_id = item.get("product_id")
        quantity = item.get("quantity")

        if product_id not in products:
            return False, f"Unknown product: {product_id}"
        if quantity is None or quantity <= 0:
            return False, "Minimum Quantity is 1."

        requested[product_id] = requested.get(product_id, 0) + quantity
        if requested[product_id] > products[product_id]["stock"]:
            return False, "Not enough stock!"
    return True, ""


def process_order(order, products, **options):
    result = {"order_id": order.get("order_id"), "customer": order.get("customer"),
              "items": order.get("items", [])}

    is_valid, reason = validate_order(order,products)

    if not is_valid:
        result["status"] = "rejected"
        result["reason"] = reason
        return result

    subtotal = calculate_order_subtotal(order,products)

    if options.get("apply_discount", True):
        discount = calculate_discount(subtotal)
    else:
        discount = 0

    if options.get("include_shipping", True):
        shipping = calculate_shipping(subtotal)
    else:
        shipping = 0


    result["discount"] = discount
    result["shipping"] = shipping
    result["total"] = subtotal - discount + shipping

    if order["payment_status"] == "pending":
        result["status"] = "pending"
        return result
    for item in order["items"]:
        product_id = item["product_id"]
        products[product_id]["stock"] -= item["quantity"]

    result["status"] = "paid"
    return result
