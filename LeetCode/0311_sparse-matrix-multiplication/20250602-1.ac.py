class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m = len(mat1)
        k = len(mat2)
        n = len(mat2[0])
        ans = [[0 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            for j in range(n):
                for u in range(k):
                    ans[i][j] += mat1[i][u] * mat2[u][j]

        return ans