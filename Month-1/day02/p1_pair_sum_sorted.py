def pair_sum_sorted(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        elif total < target:
            left += 1
        else:
            right -= 1
    return []

print(pair_sum_sorted([1, 3, 4, 6, 8], 10))  # [2, 3]
print(pair_sum_sorted([2, 7, 11, 15], 9))    # [0, 1]
print(pair_sum_sorted([-3, 0, 5, 9], 6))     # [0, 3]