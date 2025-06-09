class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        s_by_g = [[] for _ in range(m)]
        for i in range(len(group)):
            if group[i] == -1:
                group[i] = m
                s_by_g.append([i])
                m += 1
            else:
                s_by_g[group[i]].append(i)

        vs = {}
        vs_g = {}

        for v in range(len(beforeItems)):
            for u in beforeItems[v]:
                if group[v] == group[u]:
                    if u not in vs:
                        vs[u] = []
                    vs[u].append(v)
                else:
                    if group[u] not in vs_g:
                        vs_g[group[u]] = []
                    vs_g[group[u]].append(group[v])

        ans = []
        states = {}
        states_g = {}

        def dfs(u: int):
            for v in vs.get(u, []):
                if v in states:
                    if states[v] == 0:
                        return False
                    else:
                        continue

                states[v] = 0
                if not dfs(v):
                    return False
                states[v] = 1
                ans.append(v)
            return True

        def dfs_g(u_g: int):
            for v_g in vs_g.get(u_g, []):
                if v_g in states_g:
                    if states_g[v_g] == 0:
                        return False
                    else:
                        continue

                states_g[v_g] = 0
                if not dfs_g(v_g):
                    return False
                states_g[v_g] = 1

                for s in s_by_g[v_g]:
                    if s in states:
                        continue
                    states[s] = 0
                    if not dfs(s):
                        return False
                    states[s] = 1
                    ans.append(s)

            return True

        for s_g in range(m):
            if s_g in states_g:
                continue

            states_g[s_g] = 0
            if not dfs_g(s_g):
                return []
            states_g[s_g] = 1

            for s in s_by_g[s_g]:
                if s in states:
                    continue
                states[s] = 0
                if not dfs(s):
                    return []
                states[s] = 1
                ans.append(s)

        return list(reversed(ans))