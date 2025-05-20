class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0

        # ... 1 3 2 ...
        # ... 4 3 2 ...
        # ... 2 3 4 ...
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if m == len(nums) - 1:
                if nums[m] > nums[m - 1]:
                    return m

                r = m - 1
                continue

            if m == 0:
                if nums[m] > nums[m + 1]:
                    return m

                l = m + 1
                continue

            if nums[m - 1] < nums[m] and nums[m] > nums[m + 1]:
                return m
            elif nums[m - 1] < nums[m] < nums[m + 1]:
                l = m + 1
            else:
                r = m - 1

        assert False
