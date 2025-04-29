class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        maximum = max(nums)
        ans, count = 0, 0

        l = 0
        for r in range(len(nums)):
            count += nums[r] == maximum
            if count < k:
                continue

            while count == k:
                ans += len(nums) - r
                count -= nums[l] == maximum
                l += 1

        return ans


# 1 3 2 3 3 1 2