dp = {
    0: 0,
    1: 1,
    2: 1
}

class Solution:
    def tribonacci(self, n: int) -> int:
        if n in dp:
            return dp[n]

        ans = self.tribonacci(n - 1) + self.tribonacci(n - 2) + self.tribonacci(n - 3)
        dp[n] = ans
        return ans