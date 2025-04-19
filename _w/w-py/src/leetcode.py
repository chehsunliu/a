import bisect


class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums = sorted(nums)
        pairs = 0

        for i, v in enumerate(nums):
            # lower - v <= v'
            # v' <= upper - v
            l = bisect.bisect_right(nums, lower - v - 1, lo=i + 1)
            r = bisect.bisect_right(nums, upper - v, lo=i + 1)
            pairs += r - l

        return pairs
