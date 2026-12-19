class Solution:
    def searchInsertPosition(self, nums: list[int], target: int) -> int:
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
        return left

sol = Solution()
print(sol.searchInsertPosition([1,3,5,6], 5))    #2
print(sol.searchInsertPosition([1,3,5,6], 2))    #1
print(sol.searchInsertPosition([1,3,5,6], 7))    #4
print(sol.searchInsertPosition([1,3,5,6], 0))    #0