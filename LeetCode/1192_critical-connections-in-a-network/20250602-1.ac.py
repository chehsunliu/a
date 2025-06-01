class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        neighbors = [[] for _ in range(n)]
        for a, b in connections:
            neighbors[a].append(b)
            neighbors[b].append(a)

        t = 0
        info = [None for _ in range(n)]
        visited = [False for _ in range(n)]
        ans = []

        def dfs(u: int, parent: int):
            nonlocal visited, neighbors, t

            for v in neighbors[u]:
                if v == parent:
                    continue

                if not visited[v]:
                    visited[v] = True
                    info[v] = [t, t]
                    t += 1
                    dfs(v, u)
                    if info[u][0] < info[v][1]:
                        ans.append([u, v])

                    info[u][1] = min(info[u][1], info[v][1])
                else:
                    info[u][1] = min(info[u][1], info[v][1])

        s = 0
        visited[s] = True
        info[s] = [t, t]
        t += 1
        dfs(s, -1)

        return ans