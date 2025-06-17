class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        n = len(matrix)
        dp = [[matrix[i][j] for j in range(n)] for i in range(n)]

        for i in range(1, n):
            for j in range(n):
                v1 = dp[i - 1][j - 1] if j >= 1 else sys.maxsize
                v2 = dp[i - 1][j]
                v3 = dp[i - 1][j + 1] if j + 1 < n else sys.maxsize
                dp[i][j] = min(v1, v2, v3) + matrix[i][j]

        return min(dp[-1])
