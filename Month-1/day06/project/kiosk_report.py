import csv
from pathlib import Path

HERE = Path(__file__).parent

# ========= load_orders =========
def load_orders(path):
    orders = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                qty = int(row["qty"])
                price = float(row["price"])
            except ValueError:
                print(f"Skipping bad row {row['order_id']}: qty={row['qty']!r}")
                continue
            orders.append({"drink": row["drink"], "qty": qty, "price": price})
    return orders


# ========= summarize =========
def summarize(orders):
    cups = {}
    revenue = {}
    for order in orders:
        drink = order["drink"]
        cups[drink] = cups.get(drink, 0) + order["qty"]
        revenue[drink] = revenue.get(drink, 0) + order["qty"] * order["price"]
    return cups, revenue


# ========= print_report =========
def print_report(cups, revenue, top_n=3):
    print("=== Daily Sales Report ===")
    print(f"Total Cups:    {sum(cups.values())}")
    print(f"Total Revenue: {sum(revenue.values()):,.2f} THB")
    print(f"Top {top_n} drinks:")
    best = sorted(cups, key=lambda d: cups[d], reverse=True)[:top_n]
    for rank, drink in enumerate(best, start=1):
        print(f"{rank}. {drink:<15} {cups[drink]:>3} cups {revenue[drink]:>9,.2f} THB")


# --------- temporary test ---------
fake_orders = [
    {"drink": "Thai Milk Tea", "qty": 2, "price": 45},
    {"drink": "Matcha Latte", "qty": 1, "price": 60},
    {"drink": "Thai Milk Tea", "qty": 1, "price": 45},
    {"drink": "Americano", "qty": 2, "price": 50},
    {"drink": "Green Tea", "qty": 3, "price": 55}
]


# ========= main =========
def main():
    orders = load_orders(HERE / "orders.csv")
    cups, revenue = summarize(orders)
    print_report(cups, revenue)

if __name__ == "__main__":
    main()