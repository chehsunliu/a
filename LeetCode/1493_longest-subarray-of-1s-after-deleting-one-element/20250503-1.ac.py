class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        max_count, count = 0, 0
        l, r = 0, 0
        zeros = 0

        while r < len(nums):
            if nums[r] == 1 or zeros < 1:
                zeros += nums[r] == 0
                count += 1
                max_count = max(max_count, count - zeros if zeros else count - 1)
                r += 1
                continue

            count -= 1
            zeros -= nums[l] == 0
            l += 1

        return max_count