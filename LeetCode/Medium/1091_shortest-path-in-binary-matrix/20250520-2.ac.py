offsets = [
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
    (1, 1),
    (1, -1),
    (-1, -1),
    (-1, 1),
]


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        ds = [[None for _ in range(n)] for _ in range(n)]

        if grid[0][0] == 1:
            return -1

        queue = []
        heapq.heappush(queue, (1, (0, 0)))
        ds[0][0] = 1

        while queue:
            _, u = heapq.heappop(queue)

            for offset in offsets:
                v = u[0] + offset[0], u[1] + offset[1]
                if v[0] < 0 or v[1] < 0 or v[0] >= n or v[1] >= n:
                    continue
                if grid[v[0]][v[1]] == 1:
                    continue
                if ds[v[0]][v[1]] is not None and ds[v[0]][v[1]] <= ds[u[0]][u[1]] + 1:
                    continue
                ds[v[0]][v[1]] = ds[u[0]][u[1]] + 1
                heapq.heappush(queue, (ds[v[0]][v[1]], v))

        return ds[-1][-1] if ds[-1][-1] is not None else -1

