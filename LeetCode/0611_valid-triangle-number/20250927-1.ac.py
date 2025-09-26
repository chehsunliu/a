import bisect


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums = sorted(nums)

        ans = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                v = nums[i] + nums[j] - 1
                k = bisect.bisect_right(nums, v, lo=j + 1)
                ans += k - j - 1

        return ans