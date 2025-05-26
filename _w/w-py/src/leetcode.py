class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))

    def find(self, i: int) -> int:
        if self.parent[i] == i:
            return i
        return self.find(self.parent[i])

    def union(self, i: int, j: int):
        p_i = self.find(i)
        p_j = self.find(j)
        self.parent[p_i] = p_j


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                x0, y0 = points[i]
                x1, y1 = points[j]
                v = abs(x1 - x0) + abs(y1 - y0)
                heapq.heappush(edges, (v, i, j))

        u = UnionFind(n)
        count = 0
        ans = 0
        while count < n - 1:
            v, i, j = heapq.heappop(edges)
            if u.find(i) == u.find(j):
                continue

            u.union(i, j)
            ans += v
            count += 1

        return ans
