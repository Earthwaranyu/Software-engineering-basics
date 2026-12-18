class Solution:
    def climbStairs(self, n: int) -> int:
        return self.ways(n, {})

    def ways(self, n, memo):
        if n <= 2:
            return n
        if n in memo:
            return memo[n]
        memo[n] = self.ways(n-1, memo) + self.ways(n-2, memo)
        return memo[n]

sol = Solution()
print(sol.climbStairs(5))     # 8
print(sol.climbStairs(45))    # 1836311903  - instant, only 87 calls