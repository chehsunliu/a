class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums = sorted(nums)
        minimum = -1

        l, r = 0, len(nums) - 1

        while l < r:
            m = nums[l] + nums[r]

            if m < k:
                l += 1
                minimum = max(minimum, m)

            else:
                r -= 1

        return minimum

# 1 8 23 24 33 34 54 75
# l                  r
# l               r