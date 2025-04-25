class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0] <= nums[-1]:
            i = bisect.bisect_left(nums, target)
            j = bisect.bisect_right(nums, target)
            return i if i < j else -1

        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[0] <= nums[m]:
                l = m + 1
            else:
                r = m - 1

        i = bisect.bisect_left(nums, target, lo=l)
        j = bisect.bisect_right(nums, target, lo=l)
        if i < j:
            return i

        i = bisect.bisect_left(nums, target, hi=l)
        j = bisect.bisect_right(nums, target, hi=l)

        return i if i < j else -1
