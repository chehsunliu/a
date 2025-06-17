class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[int(matrix[i][j]) for j in range(n)] for i in range(m)]
        k_bound = min(m, n)

        for k in range(1, k_bound + 1):
            for i in range(k, m):
                for j in range(k, n):
                    if dp[i][j] < k or dp[i - 1][j] < k or dp[i][j - 1] < k or dp[i - 1][j - 1] < k:
                        continue

                    dp[i][j] = k + 1

        a = max([max(dp[i]) for i in range(m)])
        return a * a