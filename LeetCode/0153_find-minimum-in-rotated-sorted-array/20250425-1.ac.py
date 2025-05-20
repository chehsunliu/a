class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[0] <= nums[m]:
                l = m + 1
            else:
                r = m - 1

        return nums[l % len(nums)]


# 4 5 6 7 8 9 1 2 3
#         ^

# 8 9 1 2 3 4 5 6 7
#         ^
