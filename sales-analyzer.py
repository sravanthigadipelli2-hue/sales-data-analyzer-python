# Retail Sales Data Analyzer

sales_data = [
    {"order_id": 101, "product": "Laptop", "category": "Electronics", "quantity": 2, "price": 55000},
    {"order_id": 102, "product": "Mouse", "category": "Accessories", "quantity": 5, "price": 500},
    {"order_id": 103, "product": "Keyboard", "category": "Accessories", "quantity": 3, "price": 1200},
    {"order_id": 104, "product": "Monitor", "category": "Electronics", "quantity": 1, "price": 15000},
    {"order_id": 105, "product": "Headphones", "category": "Accessories", "quantity": 4, "price": 2000},
]

def analyze_sales(data):
    total_revenue = 0
    category_sales = {}
    highest_order = None
    max_order_value = 0

    for item in data:
        order_value = item["quantity"] * item["price"]
        total_revenue += order_value

        # Track sales by category
        category = item["category"]
        category_sales[category] = category_sales.get(category, 0) + order_value

        # Find highest value order
        if order_value > max_order_value:
            max_order_value = order_value
            highest_order = item["product"]

    return total_revenue, category_sales, highest_order, max_order_value

if __name__ == "__main__":
    revenue, cat_breakdown, top_product, top_value = analyze_sales(sales_data)

    print("=== SALES SUMMARY REPORT ===")
    print(f"Total Revenue: Rs. {revenue:,}")
    print("\nRevenue by Category:")
    for cat, amount in cat_breakdown.items():
        print(f" - {cat}: Rs. {amount:,}")
    print(f"\nHighest Single Order: {top_product} (Rs. {top_value:,})")
