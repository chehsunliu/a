class Solution:
    def alienOrder(self, words: List[str]) -> str:
        neighbors = {}
        cs = set()
        for w in words:
            for c in w:
                cs.add(c)

        def f(l: int, r: int, j: int):
            c1 = words[l][j] if j < len(words[l]) else " "
            index = l
            groups = []
            mx = len(words[l])

            for i in range(l, r):
                c2 = words[i][j] if j < len(words[i]) else " "
                if c1 == c2:
                    mx = max(mx, len(words[i]))
                    continue

                groups.append((index, i, mx))
                index = i

                if c1 not in neighbors:
                    neighbors[c1] = set()
                neighbors[c1].add(c2)
                c1 = c2

            groups.append((index, r, mx))
            for l2, r2, mx in groups:
                if j + 1 >= mx:
                    continue
                f(l2, r2, j + 1)

        f(0, len(words), 0)

        states = {}
        ans = []

        def dfs(u: str):
            for v in neighbors.get(u, set()):
                if v == " ":
                    return False
                if v in states:
                    if states[v] == 1:
                        return False
                    else:
                        continue

                states[v] = 1
                if not dfs(v):
                    return False

                states[v] = 2
                ans.append(v)

            return True

        for c in cs:
            if c in states:
                continue

            states[c] = 1
            if not dfs(c):
                return ""
            states[c] = 2
            ans.append(c)

        return "".join(reversed(ans))


# wrt
# wrf
# er
# ett
# rftt