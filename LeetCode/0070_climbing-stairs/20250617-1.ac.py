class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0 for _ in range(max(2, n))]
        dp[0] = 1
        dp[1] = 2
        for i in range(2, n):
            dp[i] = dp[i - 2] + dp[i - 1]
        return dp[n - 1]


"""
dp[1] = 1 (1)
dp[2] = 2 (11 or 2)
dp[3] = dp[1] + dp[1] + dp[2]
dp[i] = dp[i - 2] + dp[i - 1]
"""