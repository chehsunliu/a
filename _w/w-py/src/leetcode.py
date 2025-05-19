offsets = [
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
]

class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        ds = [[None for _ in range(len(mat[0]))] for _ in range(len(mat))]

        queue = deque()
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                if mat[i][j] != 0:
                    continue

                ds[i][j] = 0
                queue.append((i, j))

        while queue:
            u = queue.popleft()

            for offset in offsets:
                v = u[0] + offset[0], u[1] + offset[1]
                if v[0] < 0 or v[1] < 0 or v[0] >= len(mat) or v[1] >= len(mat[0]):
                    continue
                if ds[v[0]][v[1]] is not None and ds[v[0]][v[1]] <= ds[u[0]][u[1]] + 1:
                    continue

                ds[v[0]][v[1]] = ds[u[0]][u[1]] + 1
                queue.append(v)

        return ds