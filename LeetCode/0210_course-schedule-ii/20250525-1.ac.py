class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        edges = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            edges[b].append(a)

        visited = [0 for _ in range(numCourses)]
        stack = []

        def dfs(u: int):
            nonlocal visited, stack

            for v in edges[u]:
                if visited[v] == 2:
                    continue
                elif visited[v] == 1:
                    return False

                visited[v] = 1
                if not dfs(v):
                    return False
                visited[v] = 2

            stack.append(u)
            return True

        for s in range(numCourses):
            if visited[s] == 2:
                continue

            assert visited[s] == 0

            visited[s] = 1
            if not dfs(s):
                return []
            visited[s] = 2

        return list(reversed(stack))
