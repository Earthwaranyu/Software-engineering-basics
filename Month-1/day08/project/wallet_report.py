import csv
from pathlib import Path

HERE = Path(__file__).parent

DAYS = 31
WEEKS = [(1, 7), (8, 14), (15, 21), (22, 28), (29, 31)]


def load_transactions(path):
    transactions = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            desc = row["description"]
            try:
                day = int(row["date"].split("-")[2])
                amount = float(row["amount"])
            except ValueError:
                print(f"Skipping {desc}: bad amount {row['amount']!r}")
                continue
            if not 1 <= day <= DAYS:
                print(f"Skipping {desc}: December has no day {day}")
                continue
            transactions.append({"day" : day, "desc": desc, "amount": amount})
    return transactions


def daily_changes(transactions):
    change = [0.0] * (DAYS + 1)
    for t in transactions:
        change[t["day"]] += t["amount"]
    return change


def running_balance(change):
    balance = [0.0] * (DAYS + 1)
    for day in range(1, DAYS + 1):
        balance[day] = balance[day - 1] + change[day]
    return balance


def net_between(balance, first_day, last_day):
    return balance[last_day] - balance[first_day - 1]


def lowest_day(balance):
    lowest = 1
    for day in range(2, DAYS + 1):
        if balance[day] < balance[lowest]:
            lowest = day
    return lowest


def print_report(change, balance):
    print("=== December Wallet Report ===")
    print("Day      Change      Balance")
    for day in range(1, DAYS + 1):
        if change[day] != 0:
            print(f"{day:>3} {change[day]:>+10,.2f} {balance[day]:>10,.2f}")
    low = lowest_day(balance)
    print(f"Lowest balance: day {low} ({balance[low]:,.2f} THB)")
    print("Net change per week:")
    for first, last in WEEKS:
        net = net_between(balance, first, last)
        print(f"  Days {first:>2}-{last:>2}: {net:>+10,.2f} THB")

# --------- temporary test ---------
transactions = load_transactions(HERE / "transactions.csv")
change = daily_changes(transactions)
balance = running_balance(change)
print_report(change, balance)

