class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l, r = 0, len(nums) - 1

        if nums[0] == nums[-1] == nums[(l + r) // 2]:
            return target in nums

        while l <= r:
            m = (l + r) // 2
            if nums[max(l - 1, 0)] <= nums[m]:
                l = m + 1
            else:
                r = m - 1

        i = bisect.bisect_left(nums, target, lo=l)
        j = bisect.bisect_right(nums, target, lo=l)
        if i != j:
            return True

        i = bisect.bisect_left(nums, target, hi=l)
        j = bisect.bisect_right(nums, target, hi=l)
        if i != j:
            return True

        return False