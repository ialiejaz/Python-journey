products = {
    "P001": {"name": "Laptop", "price": 1200, "category": "Electronics", "stock": 10},
    "P002": {"name": "Mouse", "price": 25, "category": "Accessories", "stock": 50},
    "P003": {"name": "Keyboard", "price": 75, "category": "Accessories", "stock": 20},
    "P004": {"name": "Monitor", "price": 300, "category": "Electronics", "stock": 15}
}

orders = [
    {
        "order_id": "ORD001", "customer": "Ali",
        "items": [
            {"product_id": "P001", "quantity": 1},
            {"product_id": "P002", "quantity": 2}
        ],
        "payment_status": "paid"
    },
    {
        "order_id": "ORD002", "customer": "Ahmed",
        "items": [
            {"product_id": "P003", "quantity": 2},
            {"product_id": "P004", "quantity": 1}
        ],
        "payment_status": "paid"
    },
    {
        "order_id": "ORD003", "customer": "Ali",
        "items": [{"product_id": "P002", "quantity": 5}],
        "payment_status": "pending"
    }
]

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
    
def validate_order(order,products):
    requested = {}

    if not order["items"]:
        return False, "Order has no items!"
    
    if order["payment_status"] not in ["paid","pending"]:
        return False, "Payment Error!"
    
    for item in order["items"]:
        product_id = item["product_id"]
        quantity = item["quantity"]

        if product_id not in products:
            return False, f"Unknown product: {product_id}"
        if quantity <= 0:
            return False, "Minimum Quantity is 1."

        requested[product_id] = requested.get(product_id, 0) + quantity
        if requested[product_id] > products[product_id]["stock"]:
            return False, "Not enough stock!"
    return True, ""

def process_order(order, products, **options):
    result = {  "order_id": order["order_id"], "customer": order["customer"], "items": order["items"]}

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

def generate_customer_report(processed_orders):
    spent = {}
    for r in processed_orders:
        if r["status"] == "paid":
            name = r["customer"]
            spent[name] = spent.get(name, 0) + r["total"]
    return spent


def find_top_customer(spent):
    if not spent:          
        return "None"
    return max(spent, key=lambda name: spent[name])

def find_unique_customers(processed_orders):
    return {r["customer"] for r in processed_orders}

def filter_by_status(processed_orders, *statuses):
    return [r for r in processed_orders if r["status"] in statuses]

def generate_sales_report(processed_orders, products):
    paid = filter_by_status(processed_orders, "paid")
    pending = filter_by_status(processed_orders, "pending")
    rejected = filter_by_status(processed_orders, "rejected")

    report = {
        "total_orders": len(processed_orders),
        "paid_orders": len(paid),
        "pending_orders": len(pending),
        "rejected_orders": len(rejected),
        "revenue": sum(r["total"] for r in paid),
        "discount": sum(r["discount"] for r in paid),
        "shipping": sum(r["shipping"] for r in paid),
    }
    return report

def generate_product_report(processed_orders, products):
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
    return [products[pid]["name"] for pid in sold if sold[pid] == highest]


def rank_customers(spent):
    return sorted(spent.items(), key=lambda pair: pair[1], reverse=True)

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

    
def run_report(orders, products):
    processed = [process_order(o, products) for o in orders]
    report = generate_sales_report(processed, products)
    top_customer = find_top_customer(generate_customer_report(processed))
    top_products = find_top_products(generate_product_report(processed, products), products)
    print_report(report, top_customer, top_products, find_low_stock(products))
    return processed


processed = run_report(orders, products)       

print("Unique customers:", find_unique_customers(processed))
print("Customer ranking:", rank_customers(generate_customer_report(processed)))

demo = {"order_id": "T1", "customer": "Test",
        "items": [{"product_id": "P003", "quantity": 4}],
        "payment_status": "pending"}
print("Without discount:", process_order(demo, products, apply_discount=False)["total"])
print("Without shipping:", process_order(demo, products, include_shipping=False)["total"])

print("\n--- Empty orders ---")
run_report([], products)

print("\n--- Empty products ---")
run_report(orders, {})

print("\n--- Bad orders ---")
for items in [
    [],                                        
    [{"product_id": "P999", "quantity": 1}],   
    [{"product_id": "P001", "quantity": 0}],   
    [{"product_id": "P001", "quantity": -2}],
    [{"product_id": "P001", "quantity": 100}], 
]:
    print(validate_order({"items": items, "payment_status": "paid"}, products))

print(validate_order({"items": [], "payment_status": "abc"}, products))
print(validate_order({"items": [{"product_id": "P001", "quantity": 1}],
                      "payment_status": "abc"}, products))

print("\n--- No low stock ---")
print(find_low_stock(products, limit=1))