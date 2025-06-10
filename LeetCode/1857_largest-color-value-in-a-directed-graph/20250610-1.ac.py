class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        n = len(colors)
        try:
            roots = find_roots(n, edges)

            vs = [[] for _ in range(n)]
            for a, b in edges:
                vs[a].append(b)

            dp = [None for _ in range(n)]

            def dfs(u: int):
                if len(vs[u]) == 0:
                    dp[u] = {colors[u]: 1}
                    return dp[u]

                if dp[u] is not None:
                    return dp[u]

                r = {}

                for v in vs[u]:
                    r_tmp = dfs(v)
                    for c, count in r_tmp.items():
                        if c not in r:
                            r[c] = 0
                        r[c] = max(r[c], count)

                r[colors[u]] = r.get(colors[u], 0) + 1
                dp[u] = r
                return dp[u]

            ans = 0
            for root in roots:
                ans = max(ans, max(dfs(root).values()))

            return ans

        except Exception as e:
            assert str(e) == "cycle"
            return -1


def find_roots(n: int, edges: list[list[int]]) -> list[int]:
    us = [[] for _ in range(n)]
    for a, b in edges:
        us[b].append(a)

    roots = []
    states = [0 for _ in range(n)]

    def dfs(v: int) -> bool:
        states[v] = 1

        for u in us[v]:
            if states[u] == 2:
                continue
            if states[u] == 1:
                raise Exception("cycle")

            dfs(u)

        states[v] = 2

        if len(us[v]) == 0:
            roots.append(v)

    for v in range(n):
        if states[v] == 2:
            continue

        dfs(v)

    return roots