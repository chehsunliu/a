class Solution:
    def longestArithSeqLength(self, nums: List[int]) -> int:
        dp = [[0] * 1001 for _ in range(501)]

        ans = 0
        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                v1, v2 = nums[i], nums[j]
                diff = v2 - v1
                if diff == 0:
                    continue
                dp[v1][diff + 500] = dp[v2][diff + 500] + 1
                ans = max(dp[v1][diff + 500], ans)

        ans += 1
        dp2 = {}
        for v in nums:
            dp2[v] = dp2.get(v, 0) + 1
            ans = max(ans, dp2[v])

        return ans