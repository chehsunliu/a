class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        s1, s2 = set(nums1), set(nums2)
        return [
            [v for v in s1 if v not in nums2],
            [v for v in s2 if v not in nums1],
        ]