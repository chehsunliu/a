class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        m = len(triangle)

        dp = [[triangle[i][j] for j in range(i + 1)] for i in range(m)]

        for i in range(1, m):
            for j in range(i + 1):
                v1 = dp[i - 1][j - 1] if j >= 1 else sys.maxsize
                v2 = dp[i - 1][j] if j < len(dp[i - 1]) else sys.maxsize
                dp[i][j] = min(v1, v2) + triangle[i][j]

        return min(dp[-1])


"""
2
3 4
6 5 7
4 1 8 3
"""