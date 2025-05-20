class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        def f(nums: list[int]):
            zeros = 0
            for v in nums:
                zeros += v == 0
            return zeros

        s1, zeros1 = sum(nums1), f(nums1)
        s2, zeros2 = sum(nums2), f(nums2)

        if zeros1 == zeros2 == 0:
            return s1 if s1 == s2 else -1

        if zeros1 == 0:
            return s1 if zeros2 + s2  <= s1 else -1

        if zeros2 == 0:
            return s2 if zeros1 + s1  <= s2 else -1

        return max(s1 + zeros1, s2 + zeros2)