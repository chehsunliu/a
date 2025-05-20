class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        days_all = {}

        def f(r0: int, c0: int):
            nonlocal days_all

            queue = deque()
            queue.append((r0, c0, 0))

            while queue:
                r, c, days = queue.popleft()
                if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]):
                    continue
                if grid[r][c] == 0:
                    continue
                if (r, c) in days_all and days_all[(r, c)] < days:
                    continue
                days_all[(r, c)] = days

                queue.append((r + 1, c, days + 1))
                queue.append((r, c + 1, days + 1))
                queue.append((r - 1, c, days + 1))
                queue.append((r, c - 1, days + 1))

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    f(i, j)

        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] != 1:
                    continue

                if (i, j) not in days_all:
                    return -1

                ans = max(ans, days_all[(i, j)])
        return ans