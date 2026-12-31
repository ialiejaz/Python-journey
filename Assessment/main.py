
import copy

from data import products, orders
from order_processing import validate_order, process_order
from reports import (generate_customer_report, find_top_customer, rank_customers,
                     find_unique_customers, generate_product_report, find_top_products,
                     find_low_stock, generate_sales_report, print_report)


def run_report(processed, products):
    report = generate_sales_report(processed, products)
    top_customer = find_top_customer(generate_customer_report(processed))
    top_products = find_top_products(generate_product_report(processed, products), products)
    print_report(report, top_customer, top_products, find_low_stock(products))

if __name__ == "__main__":
    working_products = copy.deepcopy(products)

    processed = [process_order(o, working_products) for o in orders]
    run_report(processed, working_products)
    run_report(processed, working_products)

    print("Unique customers:", find_unique_customers(processed))
    print("Customer ranking:", rank_customers(generate_customer_report(processed)))

    demo = {"order_id": "T1", "customer": "Test",
            "items": [{"product_id": "P003", "quantity": 4}],
            "payment_status": "pending"}
    print("Without discount:", process_order(demo, working_products, apply_discount=False, reserve_pending=False)["total"])
    print("Without shipping:", process_order(demo, working_products, include_shipping=False, reserve_pending=False)["total"])

    print("\n--- Empty orders ---")
    run_report([], working_products)

    print("\n--- Empty products ---")
    run_report([process_order(o, {}) for o in orders], {})

    print("\n--- Bad orders ---")
    for items in [
        [],
        [{"product_id": "P999", "quantity": 1}],
        [{"product_id": "P001", "quantity": 0}],
        [{"product_id": "P001", "quantity": -2}],
        [{"product_id": "P001", "quantity": 100}],
    ]:
        print(validate_order({"items": items, "payment_status": "paid"}, working_products))

    print(validate_order({"items": [], "payment_status": "abc"}, working_products))
    print(validate_order({"items": [{"product_id": "P001", "quantity": 1}],
                        "payment_status": "abc"}, working_products))
