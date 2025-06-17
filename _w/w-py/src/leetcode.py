class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        counts = {}
        for v in nums:
            counts[v] = counts.get(v, 0) + 1

        mx = max(nums)
        dp = [[0, 0] for _ in range(mx + 1)]

        for v in range(1, mx + 1):
            count = counts.get(v, 0)
            if count == 0:
                dp[v][0] = dp[v][1] = max(dp[v - 1])
            else:
                dp[v][0] = max(dp[v - 1])
                dp[v][1] = dp[v - 1][0] + v * count

        return max(dp[-1])

"""
   8  9 10
0 45 32 54
1 32 54 42
"""
