def can_attend_all(meetings):
    ordered = sorted(meetings, key=lambda m: m[0])
    for i in range(1, len(ordered)):
        if ordered[i][0] < ordered[i - 1][1]:
            return False
    return True

print(can_attend_all([[9, 10], [13, 14], [10, 12]]))  # True
print(can_attend_all([[9, 11], [10, 12]]))            # False
print(can_attend_all([]))                             # True (loop runs 0 times)