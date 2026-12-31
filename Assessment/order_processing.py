# Validate and process orders

import copy

from calculations import calculate_order_subtotal, calculate_discount, calculate_shipping


def validate_order(order, products):
    requested = {}

    if not isinstance(order, dict):
        return False, "Order must be a dictionary."

    items = order.get("items")
    if items is None or (isinstance(items, (list, tuple)) and len(items) == 0):
        return False, "Order has no items!"
    if not isinstance(items, (list, tuple)):
        return False, "Order items must be a list."

    payment_status = order.get("payment_status")
    if not isinstance(payment_status, str) or payment_status.strip().lower() not in ("paid", "pending"):
        return False, "Payment Error!"

    for item in items:
        if not isinstance(item, dict):
            return False, "Invalid order item."

        product_id = item.get("product_id")
        quantity = item.get("quantity")

        try:
            in_products = product_id in products
        except TypeError:
            return False, f"Invalid product ID: {product_id}"

        if not in_products:
            return False, f"Unknown product: {product_id}"
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            return False, "Minimum Quantity is 1."

        requested[product_id] = requested.get(product_id, 0) + quantity
        if requested[product_id] > products[product_id]["stock"]:
            return False, "Not enough stock!"
    return True, ""


def process_order(order, products, **options):
    if isinstance(order, dict):
        raw_items = order.get("items")
        items_copy = copy.deepcopy(raw_items) if isinstance(raw_items, (list, tuple)) else []
        result = {
            "order_id": order.get("order_id"),
            "customer": order.get("customer"),
            "items": items_copy,
        }
    else:
        result = {"order_id": None, "customer": None, "items": []}

    is_valid, reason = validate_order(order, products)

    if not is_valid:
        result["status"] = "rejected"
        result["reason"] = reason
        return result

    subtotal = calculate_order_subtotal(order, products)

    if options.get("apply_discount", True):
        discount = calculate_discount(subtotal)
    else:
        discount = 0

    if options.get("include_shipping", True):
        shipping_basis = subtotal - discount if options.get("shipping_after_discount", False) else subtotal
        shipping = calculate_shipping(shipping_basis)
    else:
        shipping = 0

    result["discount"] = discount
    result["shipping"] = shipping
    result["total"] = round(subtotal - discount + shipping, 2)

    normalized_status = order["payment_status"].strip().lower()
    reserve_pending = options.get("reserve_pending", True)
    update_stock = options.get("update_stock", True)

    if normalized_status == "pending":
        if update_stock and reserve_pending:
            for item in order["items"]:
                product_id = item["product_id"]
                products[product_id]["stock"] -= item["quantity"]
        result["status"] = "pending"
        return result

    if update_stock:
        for item in order["items"]:
            product_id = item["product_id"]
            products[product_id]["stock"] -= item["quantity"]

    result["status"] = "paid"
    return result
