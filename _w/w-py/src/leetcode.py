class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n == 1:
            return 1
        edges = {}
        edges2 = {}
        for a, b in trust:
            if b not in edges:
                edges[b] = []
            if a not in edges2:
                edges2[a] = []
            edges[b].append(a)
            edges2[a].append(b)

        for k, v in edges.items():
            if len(v) == n - 1 and k not in edges2:
                return k

        return -1