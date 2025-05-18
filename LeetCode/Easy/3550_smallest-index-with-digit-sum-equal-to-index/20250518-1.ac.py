class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            v = nums[i]
            s = 0
            while v > 0:
                s += v % 10
                v //= 10
            if s == i:
                return i

        return -1