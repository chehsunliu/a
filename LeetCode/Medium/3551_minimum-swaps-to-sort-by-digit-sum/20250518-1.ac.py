class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        def digit_sum(v: int) -> int:
            s = 0
            while v > 0:
                s += v % 10
                v //= 10
            return s

        nums2 = [(digit_sum(v), v) for v in nums]
        nums2 = [v for s, v in sorted(nums2)]

        indices = {}
        for i in range(len(nums)):
            indices[nums[i]] = i

        count = 0
        for i in range(len(nums)):
            if nums[i] == nums2[i]:
                continue

            j = indices[nums2[i]]
            nums[i], nums[j] = nums[j], nums[i]

            indices[nums[i]] = i
            indices[nums[j]] = j
            count += 1

        return count