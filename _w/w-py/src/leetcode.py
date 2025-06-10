class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        n = len(colors)
        try:
            vs = [[] for _ in range(n)]
            for a, b in edges:
                vs[a].append(b)

            dp = [None for _ in range(n)]
            states = [0 for _ in range(n)]

            def dfs(u: int):
                if len(vs[u]) == 0:
                    states[u] = 2
                    dp[u] = {colors[u]: 1}
                    return dp[u]

                if dp[u] is not None:
                    return dp[u]

                states[u] = 1
                r = {}

                for v in vs[u]:
                    if states[v] == 1:
                        raise Exception("cycle")

                    r_tmp = dfs(v)
                    for c, count in r_tmp.items():
                        if c not in r:
                            r[c] = 0
                        r[c] = max(r[c], count)

                states[u] = 2
                r[colors[u]] = r.get(colors[u], 0) + 1
                dp[u] = r
                return dp[u]

            ans = 0
            for v in range(n):
                ans = max(ans, max(dfs(v).values()))

            return ans

        except Exception as e:
            assert str(e) == "cycle"
            return -1
