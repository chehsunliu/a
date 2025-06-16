class Solution:
    def numWays(self, n: int, k: int) -> int:
        dp = [0 for _ in range(max(2, n))]
        dp[0] = k
        dp[1] = k * k

        for i in range(2, n):
            dp[i] = (dp[i - 1] + dp[i - 2]) * (k - 1)

        return dp[n - 1]


# f(1) = k
# f(2) = k * k
# f(i) = f(i - 1) * (k - 1) + f(i - 2) * (k - 1)
#      = [f(i - 1) + f(i - 2)] * (k - 1)