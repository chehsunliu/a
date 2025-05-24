class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        m = {}
        for u, v in edges:
            if u not in m:
                m[u] = []
            if v not in m:
                m[v] = []
            m[u].append(v)
            m[v].append(u)

        depth = 0
        visited = set()
        def f(u, d):
            nonlocal m, depth

            z = False
            for v in m[u]:
                if v in visited:
                    continue
                z = True
                visited.add(v)
                f(v, d + 1)
            if not z:
                depth = max(depth, d)
        visited.add(1)
        f(1, 0)

        ans = 0
        d1 = depth
        v1 = depth
        d2 = 1
        v2 = 1

        for _ in range((depth + 1) // 2):
            ans += v1 // v2
            v1 = v1 * (d1 - 1) * (d1 - 2)
            v2 = v2 * (d2 + 1) * (d2 + 2)
            d1 -= 2
            d2 += 2
        return ans % 1000000007

# 10  10 9 8  10 9 8 7 6   10 9 8 7 6 5 4
# 1   1 2 3   1 2 3 4 5     1 2 3 4 5 6 7
# 7
# 3