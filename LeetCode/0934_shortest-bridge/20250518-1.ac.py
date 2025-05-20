offsets = [
    (1, 0),
    (0, 1),
    (-1, 0),
    (0, -1),
]


class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        grid = create_labeled_grid(grid)
        print_grid(grid)

        ds = [[None for _ in range(len(grid[0]))] for _ in range(len(grid))]

        queue = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0 or grid[i][j] == 2:
                    continue

                queue.append((0, (i, j)))
                ds[i][j] = 0

        ans = None
        while queue:
            d, u = queue.popleft()

            for offset in offsets:
                v0, v1 = u[0] + offset[0], u[1] + offset[1]
                if v0 < 0 or v1 < 0 or v0 >= len(grid) or v1 >= len(grid[0]):
                    continue
                if grid[v0][v1] == 1:
                    continue
                if grid[v0][v1] == 2:
                    if ans is None:
                        ans = d
                    else:
                        ans = min(ans, d)
                    continue

                if ds[v0][v1] is not None and ds[v0][v1] <= d + 1:
                    continue

                ds[v0][v1] = d + 1
                queue.append((ds[v0][v1], (v0, v1)))

        return ans


def print_grid(grid: list[list[int]]) -> None:
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            sys.stdout.write("%d" % grid[i][j])
        print()


def create_labeled_grid(grid: list[list[int]]) -> list[list[int]]:
    new_grid = [[None for _ in range(len(grid[0]))] for _ in range(len(grid))]

    label = 1
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 0:
                new_grid[i][j] = 0
                continue

            if new_grid[i][j] is not None:
                continue

            queue = deque()
            queue.append((i, j))
            new_grid[i][j] = label

            while queue:
                u = queue.popleft()

                offsets = [
                    (1, 0),
                    (0, 1),
                    (-1, 0),
                    (0, -1),
                ]
                for offset in offsets:
                    v = u[0] + offset[0], u[1] + offset[1]
                    if v[0] < 0 or v[1] < 0 or v[0] >= len(grid) or v[1] >= len(grid[0]):
                        continue
                    if grid[v[0]][v[1]] == 0:
                        continue
                    if new_grid[v[0]][v[1]] is not None:
                        continue
                    new_grid[v[0]][v[1]] = label
                    queue.append(v)

            label += 1
    return new_grid