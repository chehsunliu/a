class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        ans = 0
        def f(index: int, count: int, v1: int, mins: list[int]):
            nonlocal ans

            if count == k:
                ans = max(ans, v1 * mins[-1])
                return
            if index >= len(nums1):
                return

            mins.append(min(mins[-1], nums2[index]) if mins else nums2[index])
            f(index + 1, count + 1, v1 + nums1[index], mins)
            if mins:
                mins.pop()
            f(index + 1, count,     v1,                mins)

        f(0, 0, 0, [])
        return ans