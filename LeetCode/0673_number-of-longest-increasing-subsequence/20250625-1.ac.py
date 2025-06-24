class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        dp_count = [1] * len(nums)

        for i in range(1, len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    if dp[i] < dp[j] + 1:
                        dp[i] = dp[j] + 1
                        dp_count[i] = dp_count[j]
                    elif dp[i] == dp[j] + 1:
                        dp_count[i] += dp_count[j]

        zz = list(zip(dp, dp_count))

        return sum([z[1] for z in zz if z[0] == max(zz)[0]])


"""
1 2 4 3 5 4 7 2
1 2 4   5   7
1 2   3 5   7
1 2   3   4 7
"""