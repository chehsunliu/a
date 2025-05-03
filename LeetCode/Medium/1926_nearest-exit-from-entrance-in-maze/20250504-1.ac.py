class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        visited = set()
        rows, cols = len(maze), len(maze[0])
        r0, c0 = entrance

        queue = deque()
        queue.append((r0, c0, 0))

        while queue:
            r, c, d = queue.popleft()
            if r < 0 or c < 0 or r >= rows or c >= cols:
                if d > 1:
                    return d - 1
                continue

            if maze[r][c] == "+" or (r, c) in visited:
                continue

            visited.add((r, c))
            queue.append((r + 1, c, d + 1))
            queue.append((r, c + 1, d + 1))
            queue.append((r - 1, c, d + 1))
            queue.append((r, c - 1, d + 1))

        return -1