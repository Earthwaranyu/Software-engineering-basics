def search(nums, target):
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(search([2, 5, 8, 12, 16, 23, 38], 23))  # 5
print(search([2, 5, 8, 12, 16, 23, 38], 7))   # -1
print(search([5], 5))                         # 0
