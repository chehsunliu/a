class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        group_no = 0
        group_map = [[None for _ in range(len(grid[0]))] for _ in range(len(grid))]

        free_groups = set()
        counts = {}

        def f(u: tuple[int, int]) -> int:
            nonlocal group_map, free_groups
            offsets = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1),
            ]
            count = 1
            for offset in offsets:
                v = u[0] + offset[0], u[1] + offset[1]
                if v[0] < 0 or v[1] < 0 or v[0] >= len(grid) or v[1] >= len(grid[0]):
                    free_groups.add(group_no)
                    continue
                if grid[v[0]][v[1]] == 0:
                    continue
                if group_map[v[0]][v[1]] is not None:
                    continue
                group_map[v[0]][v[1]] = group_map[u[0]][u[1]]
                count += f(v)

            return count

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0 or group_map[i][j] is not None:
                    continue
                group_map[i][j] = group_no
                counts[group_no] = f((i, j))
                group_no += 1

        ans = 0
        for i in range(group_no):
            if i in free_groups:
                continue
            ans += counts[i]
        return ans