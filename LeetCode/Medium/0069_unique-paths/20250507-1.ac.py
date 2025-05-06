dp = {}

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        global dp

        if m == 1 or n == 1:
            return 1

        if (m, n) in dp:
            return dp[(m, n)]

        ans = self.uniquePaths(m - 1, n) + self.uniquePaths(m, n - 1)
        dp[(m, n)] = ans
        return ans

# f()