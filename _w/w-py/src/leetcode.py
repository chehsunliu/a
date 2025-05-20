class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        group_no = 0
        free_groups = set()
        group_map = [[None for _ in range(len(grid[0]))] for _ in range(len(grid))]

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 or group_map[i][j] is not None:
                    continue

                queue = deque()
                queue.append((i, j))
                group_map[i][j] = group_no

                while queue:
                    u = queue.popleft()

                    offsets = [
                        (1, 0),
                        (-1, 0),
                        (0, 1),
                        (0, -1),
                    ]
                    for offset in offsets:
                        v = u[0] + offset[0], u[1] + offset[1]
                        if v[0] < 0 or v[1] < 0 or v[0] >= len(grid) or v[1] >= len(grid[0]):
                            free_groups.add(group_no)
                            continue
                        if grid[v[0]][v[1]] == 1 or group_map[v[0]][v[1]] is not None:
                            continue
                        group_map[v[0]][v[1]] = group_no
                        queue.append(v)

                group_no += 1
        return group_no - len(free_groups)