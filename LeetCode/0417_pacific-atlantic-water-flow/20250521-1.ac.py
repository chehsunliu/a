class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        def f(nodes: list[tuple[int, int]]):
            visited = [[False for _ in range(len(heights[0]))] for _ in range(len(heights))]

            queue = deque()
            for u in nodes:
                queue.append(u)
                visited[u[0]][u[1]] = True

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
                    if v[0] < 0 or v[1] < 0 or v[0] >= len(heights) or v[1] >= len(heights[0]):
                        continue
                    if heights[v[0]][v[1]] < heights[u[0]][u[1]] or visited[v[0]][v[1]]:
                        continue
                    visited[v[0]][v[1]] = True
                    queue.append(v)

            return visited

        nodes1, nodes2 = [], []
        for i in range(len(heights)):
            nodes1.append((i, 0))
            nodes2.append((i, len(heights[0]) - 1))
        for j in range(len(heights[0])):
            nodes1.append((0, j))
            nodes2.append((len(heights) - 1, j))

        visited1 = f(nodes1)
        visited2 = f(nodes2)

        ans = []
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if visited1[i][j] and visited2[i][j]:
                    ans.append((i, j))

        return ans