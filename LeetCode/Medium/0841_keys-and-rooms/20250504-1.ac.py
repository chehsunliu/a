class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        n = len(rooms)
        visited = [False for _ in range(n)]

        queue = deque()
        queue.append(0)

        while queue:
            i = queue.popleft()
            if visited[i]:
                continue

            visited[i] = True
            for j in rooms[i]:
                queue.append(j)

        return all(visited)
