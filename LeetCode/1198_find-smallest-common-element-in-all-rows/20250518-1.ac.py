class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        m = {}
        for i in range(len(mat)):
            for v in mat[i]:
                m[v] = m.get(v, 0) + 1

        ans = None
        for k, v in m.items():
            if v < len(mat):
                continue

            if ans is None:
                ans = k
            else:
                ans = min(ans, k)

        return ans if ans is not None else -1