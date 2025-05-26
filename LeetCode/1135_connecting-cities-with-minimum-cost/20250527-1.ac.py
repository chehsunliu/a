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
    def minimumCost(self, n: int, connections: List[List[int]]) -> int:
        ans = 0
        edges = sorted([(w, x - 1, y - 1) for x, y, w in connections])

        u = UnionFind(n)
        for w, x, y in edges:
            if u.find(x) != u.find(y):
                u.union(x, y)
                ans += w

        v = u.find(0)
        for i in range(1, n):
            if u.find(i) != v:
                return -1

        return ans