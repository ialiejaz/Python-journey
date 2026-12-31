# Build and print the reports

def _is_valid_customer(name):
    return name is not None and not (isinstance(name, str) and not name.strip())


def generate_customer_report(processed_orders):
    spent = {}
    for r in processed_orders:
        if r["status"] == "paid":
            name = r.get("customer")
            if _is_valid_customer(name):
                spent[name] = round(spent.get(name, 0) + r["total"], 2)
    return spent


def find_top_customer(spent):
    if not spent:
        return "None"
    highest = max(spent.values())
    winners = [name for name, total in spent.items() if total == highest]
    return ", ".join(str(name) for name in winners)


def rank_customers(spent):
    return sorted(spent.items(), key=lambda pair: pair[1], reverse=True)


def find_unique_customers(processed_orders):
    return {
        r.get("customer")
        for r in processed_orders
        if r.get("status") != "rejected" and _is_valid_customer(r.get("customer"))
    }


def generate_product_report(processed_orders, products=None):
    sold = {}
    for r in processed_orders:
        if r["status"] == "paid":
            for item in r["items"]:
                product_id = item["product_id"]
                sold[product_id] = sold.get(product_id, 0) + item["quantity"]
    return sold


def find_top_products(sold, products):
    if not sold:
        return []
    highest = max(sold.values())
    return [
        products[pid]["name"] if pid in products else f"Unknown ({pid})"
        for pid in sold
        if sold[pid] == highest
    ]


# LEGB: is_low() does not create "limit" itself. Python looks in is_low's
# Local scope first, then finds limit in the Enclosing function,
# make_low_stock_checker(). "product" is Local to is_low().

def make_low_stock_checker(limit):
    def is_low(product):
        return product["stock"] < limit
    return is_low


def find_low_stock(products, limit=10):
    is_low = make_low_stock_checker(limit)
    return [p["name"] for p in products.values() if is_low(p)]


def filter_by_status(processed_orders, *statuses):
    return [r for r in processed_orders if r["status"] in statuses]


def generate_sales_report(processed_orders, products=None):
    paid = filter_by_status(processed_orders, "paid")
    pending = filter_by_status(processed_orders, "pending")
    rejected = filter_by_status(processed_orders, "rejected")

    report = {
        "total_orders": len(processed_orders),
        "paid_orders": len(paid),
        "pending_orders": len(pending),
        "rejected_orders": len(rejected),
        "revenue": round(sum(r["total"] for r in paid), 2),
        "discount": round(sum(r["discount"] for r in paid), 2),
        "shipping": round(sum(r["shipping"] for r in paid), 2),
    }
    return report


def print_report(report, top_customer, top_products, low_stock):
    print("========== SALES REPORT ==========\n")
    print(f"Total Orders: {report['total_orders']}")
    print(f"Paid Orders: {report['paid_orders']}")
    print(f"Pending Orders: {report['pending_orders']}")
    print(f"Rejected Orders: {report['rejected_orders']}\n")
    print(f"Total Revenue: ${report['revenue']:.2f}")
    print(f"Total Discount: ${report['discount']:.2f}")
    print(f"Total Shipping: ${report['shipping']:.2f}\n")
    print(f"Top Customer: {top_customer}")
    print(f"Top Selling Product: {', '.join(top_products) or 'None'}\n")
    print("Low Stock Products:")
    for name in low_stock or ["None"]:
        print(f"- {name}")
    print("\n==================================")
