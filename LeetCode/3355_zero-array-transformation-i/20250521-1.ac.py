class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        ds = [0 for _ in range(len(nums) + 1)]
        for l, r in queries:
            ds[l] += 1
            ds[r + 1] -= 1

        d, count = 0, 0
        for i in range(len(nums)):
            d += ds[i]
            count += nums[i] <= d

        return count == len(nums)

# 0 1
# 0 4
# 1 2
# 2 5

# 0 1
# 1 2
# 0 4
# 2 5

# 11 22 33 44 55 66 77 88
# +2 +1 +1
#       -1 -1    -1 -1

#  4  3  2  1
# +1 +1
#          -1 -1
#  1  2  2  1
#  3  1  0  0