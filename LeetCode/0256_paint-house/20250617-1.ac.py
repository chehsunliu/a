class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        dp = [[None for _ in range(3)] for _ in range(len(costs))]

        for j in range(3):
            dp[0][j] = costs[0][j]

        for i in range(1, len(costs)):
            dp[i][0] = min(dp[i - 1][1], dp[i - 1][2]) + costs[i][0]
            dp[i][1] = min(dp[i - 1][2], dp[i - 1][0]) + costs[i][1]
            dp[i][2] = min(dp[i - 1][0], dp[i - 1][1]) + costs[i][2]

        return min(dp[-1])

"""
dp[0][0] = costs[0][0]
dp[0][1] = costs[0][1]
dp[0][2] = costs[0][2]

dp[1][0] = min{ dp[0][1] + costs[1][0], dp[0][2] + costs[1][0] }
"""