class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        ans = set()
        visited = [False for _ in graph]

        def f(index: int):
            if index in ans:
                return True

            if len(graph[index]) == 0:
                ans.add(index)
                return True

            if visited[index]:
                return False

            visited[index] = True
            if all([f(i) for i in graph[index]]):
                ans.add(index)
                return True

            return False

        for i in range(len(graph)):
            f(i)

        return sorted(ans)