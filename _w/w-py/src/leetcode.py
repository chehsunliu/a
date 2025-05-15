class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        paths = []

        def f(u: int, path: list[int]):
            if u == len(graph) - 1:
                paths.append(path[:])
                return

            for v in graph[u]:
                path.append(v)
                f(v, path)
                path.pop()

        f(0, [0])
        return paths