class Solution:
    def shortestDistance(self, maze: List[List[int]], start: List[int], destination: List[int]) -> int:
        start = (start[0], start[1])
        end = (destination[0], destination[1])

        def move(u: tuple[int, int], dx: tuple[int, int]) -> tuple[int, int]:
            return u[0] + dx[0], u[1] + dx[1]

        def is_wall(u: tuple[int, int]) -> bool:
            if u[0] < 0 or u[1] < 0 or u[0] >= len(maze) or u[1] >= len(maze[0]):
                return True

            return maze[u[0]][u[1]] == 1

        ds = {}

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1),
        ]
        queue = []
        for dx in directions:
            v = move(start, dx)
            if is_wall(v):
                continue
            heapq.heappush(queue, (0, v, dx))

        while queue:
            steps, u, old_dx = heappop(queue)

            u_next = move(u, old_dx)
            if not is_wall(u_next):
                heapq.heappush(queue, (steps + 1, u_next, old_dx))

            else:
                if u in ds and ds[u] <= steps + 1:
                    continue

                ds[u] = steps + 1
                for dx in directions:
                    if is_wall(move(u, dx)):
                        continue

                    heapq.heappush(queue, (steps, u, dx))

        return ds[end] if end in ds else -1