class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
        ans = []
        l, r = toBeRemoved

        for a, b in intervals:
            if b <= l or r <= a:
                ans.append((a, b))
                continue

            if a < l:
                ans.append((a, l))
            if r < b:
                ans.append((r, b))

        return ans