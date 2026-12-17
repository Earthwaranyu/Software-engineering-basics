def running_sum(nums):
    sums = []
    total = 0
    for num in nums:
        total += num
        sums.append(total)
    return sums

print(running_sum([3, 1, 4, 1, 5]))   # [3, 4, 8, 9, 14]
print(running_sum([]))                # []