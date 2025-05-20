class Solution:
    def maximalNetworkRank(self, n: int, roads: List[List[int]]) -> int:
        edges = [set() for _ in range(n)]
        for a, b in roads:
            edges[a].add(b)
            edges[b].add(a)

        ans = 0
        for a in range(n):
            for b in range(a + 1, n):
                ans = max(ans, len(edges[a]) + len(edges[b]) - (b in edges[a]))

        return ans