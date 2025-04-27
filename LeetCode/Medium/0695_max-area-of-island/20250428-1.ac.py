class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        labels = []
        for _ in range(len(grid)):
            labels.append([None] * len(grid[0]))

        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    continue
                if labels[i][j] is not None:
                    continue

                count = 0
                queue = deque()
                queue.append((i, j))

                while len(queue) > 0:
                    r, c = queue.popleft()
                    if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                        continue
                    if labels[r][c] is not None or grid[r][c] == 0:
                        continue

                    labels[r][c] = 1
                    count += 1
                    queue.append((r - 1, c))
                    queue.append((r, c - 1))
                    queue.append((r + 1, c))
                    queue.append((r, c + 1))

                ans = max(ans, count)

        return ans
