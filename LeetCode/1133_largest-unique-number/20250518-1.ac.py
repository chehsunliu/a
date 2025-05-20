class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        m = {}
        for v in nums:
            m[v] = m.get(v, 0) + 1

        ans = -1
        for k, v in m.items():
            if v > 1:
                continue

            ans = max(ans, k)

        return ans