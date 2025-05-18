class Solution:
    def anagramMappings(self, nums1: List[int], nums2: List[int]) -> List[int]:
        indices2 = {}
        for j in range(len(nums2)):
            if nums2[j] not in indices2:
                indices2[nums2[j]] = set()
            indices2[nums2[j]].add(j)

        ans = [None for _ in range(len(nums1))]
        for i in range(len(nums1)):
            js = indices2[nums1[i]]
            ans[i] = js.pop()

        return ans
