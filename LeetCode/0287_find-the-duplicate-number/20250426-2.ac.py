class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        def count(nums: list[int], x: int) -> int:
            return sum([v <= x for v in nums])

        l, r = 1, len(nums)
        while l <= r:
            m = (l + r) // 2
            if count(nums, m) <= m:
                l = m + 1
            else:
                r = m - 1

        return l


# 1 2 3 4 4 5