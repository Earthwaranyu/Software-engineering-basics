def subarray_sum(nums, k):
    total = 0
    count = 0
    seen = {0: 1}
    for num in nums:
        total += num
        count += seen.get(total - k, 0)
        seen[total] = seen.get(total, 0) + 1
    return count

print(subarray_sum([1, 1, 1], 2))    # 2
print(subarray_sum([1, 2, 3], 3))    # 2
print(subarray_sum([1, -1, 0], 0))   # 3

