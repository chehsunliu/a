class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        edges = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            edges[b].append(a)

        visited = [0 for _ in range(numCourses)]

        def dfs(u: int):
            nonlocal visited

            for v in edges[u]:
                if visited[v] == 2:
                    continue
                elif visited[v] == 1:
                    return False

                visited[v] = 1
                if not dfs(v):
                    return False
                visited[v] = 2

            return True

        for s in range(numCourses):
            if visited[s] == 2:
                continue

            assert visited[s] == 0

            visited[s] = 1
            if not dfs(s):
                return False
            visited[s] = 2

        return True
