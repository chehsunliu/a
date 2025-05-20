class Solution:
    def countElements(self, arr: List[int]) -> int:
        m = {}
        for v in arr:
            m[v] = m.get(v, 0) + 1

        count = 0
        for v in arr:
            count += (v + 1) in m

        return count