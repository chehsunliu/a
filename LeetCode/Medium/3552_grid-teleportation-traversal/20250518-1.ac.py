offsets = [
    (1, 0),
    (0, 1),
    (-1, 0),
    (0, -1),
]


class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        ports = create_ports(matrix)

        queue = [(0, (0, 0))]
        ds = [[None for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
        ds[0][0] = 0

        while queue:
            d, u = heapq.heappop(queue)
            if u[0] == len(matrix) - 1 and u[1] == len(matrix[0]) - 1:
                break

            for offset in offsets:
                v = u[0] + offset[0], u[1] + offset[1]
                if v[0] < 0 or v[1] < 0 or v[0] >= len(matrix) or v[1] >= len(matrix[0]):
                    continue
                if matrix[v[0]][v[1]] == "#":
                    continue
                if ds[v[0]][v[1]] is not None and ds[v[0]][v[1]] <= d + 1:
                    continue
                ds[v[0]][v[1]] = d + 1
                heapq.heappush(queue, (ds[v[0]][v[1]], v))

            if matrix[u[0]][u[1]] not in ports:
                continue

            for v in ports[matrix[u[0]][u[1]]]:
                if ds[v[0]][v[1]] is not None and ds[v[0]][v[1]] <= d:
                    continue

                ds[v[0]][v[1]] = d
                heapq.heappush(queue, (ds[v[0]][v[1]], v))

            del ports[matrix[u[0]][u[1]]]

        # for i in range(len(matrix)):
        #     for j in range(len(matrix[0])):
        #         sys.stdout.write("%5s" % str(ds[i][j]))
        #     print()
        return ds[-1][-1] if ds[-1][-1] is not None else -1


def create_ports(matrix: list[str]):
    ports = {}
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            c = matrix[i][j]
            if not c.isalpha():
                continue
            if c not in ports:
                ports[c] = set()
            ports[c].add((i, j))
    return ports