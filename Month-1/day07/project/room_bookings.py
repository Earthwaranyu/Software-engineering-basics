import csv
from csv import DictReader
from pathlib import Path

HERE = Path(__file__).parent


# ========= to_minutes / to_hhmm =========
def to_minutes(text):
    hour, minute = text.split(":")
    return int(hour) * 60 + int(minute)

def to_hhmm(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


# ========= load_bookings =========
def load_bookings(path):
    bookings = []
    with open(path, newline="") as f:
        for row in DictReader(f):
            bid = row["booking_id"]
            try:
                start = to_minutes(row["start"])
                end = to_minutes(row["end"])
            except ValueError:
                print(f"Skipping row {bid}: bad time {row['start']}-{row['end']}")
                continue
            if end <= start:
                print(f"Skipping row {bid}: ends before it starts")
                continue
            bookings.append({"room" : row["room"], "name" : row["name"],
                             "start" : start, "end" : end})
    return bookings


# ========= group_by_room =========
def group_by_room(bookings):
    rooms = {}
    for b in bookings:
        if b["room"] not in rooms:
            rooms[b["room"]] = []
        rooms[b["room"]].append(b)
    return rooms


# ========= find_clashes =========
def find_clashes(bookings):
    ordered = sorted(bookings, key=lambda b: b["start"])
    clashes = []
    latest = ordered[0]
    for b in ordered[1:]:
        if b["start"] < latest["end"]:
            clashes.append((latest, b))
        if b["end"] > latest["end"]:
            latest = b
    return clashes


# ========= merge_busy =========
def merge_busy(bookings):
    ordered = sorted(bookings, key=lambda b: b["start"])
    busy = []
    for b in ordered:
        if busy and b["start"] <= busy[-1][1]:
            busy[-1][1] = max(busy[-1][1], b["end"])
        else:
            busy.append([b["start"], b["end"]])
    return busy


# ========= print_report =========
def print_report(rooms):
    for room in sorted(rooms):
        bookings = sorted(rooms[room], key=lambda b: b["start"])
        print(f" === Room {room} ===")
        for b in bookings:
            print(f"    {to_hhmm(b['start'])}-{to_hhmm(b['end'])}  {b['name']}")
        clashes = find_clashes(bookings)
        if clashes:
            for first, second in clashes:
                print(f"    CLASH: {second['name']} overlaps {first['name']}")
        else:
            print("    No clashes")
        blocks = []
        for start, end in merge_busy(bookings):
            blocks.append(f"{to_hhmm(start)}-{to_hhmm(end)}")
        print("    Busy: " + ", " .join(blocks))


# ========= main =========
def main():
    bookings = load_bookings(HERE / "bookings.csv")
    rooms = group_by_room(bookings)
    print_report(rooms)


if __name__ == "__main__":
    main()


