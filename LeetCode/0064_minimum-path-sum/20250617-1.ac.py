class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        dp = [[0 for _ in range(n)] for _ in range(m)]
        dp[0][0] = grid[0][0]

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue

                dp[i][j] = grid[i][j] + \
                    min(dp[i - 1][j] if i >= 1 else 1_000_000_000, dp[i][j - 1] if j >= 1 else 1_000_000_000)

        return dp[-1][-1]


"""
1 4 5
2 7 6
6 8 7
"""