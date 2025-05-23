
class Solution:
    def equationsPossible(self, equations: List[str]) -> bool:
        s = "abcdefghijklmnopqrstuvwxyz"

        edges = {}
        for c in s:
            edges[c] = set()

        pairs = []
        for eq in equations:
            c1, c2 = eq[0], eq[3]
            symbol = eq[1]
            if symbol == "=":
                edges[c1].add(c2)
                edges[c2].add(c1)
            else:
                pairs.append((c1, c2))

        groups = {}
        g = 0
        for c in s:
            if c in groups:
                continue

            queue = deque()
            queue.append(c)
            groups[c] = g

            while queue:
                u = queue.popleft()
                if u not in edges:
                    continue

                for v in edges[u]:
                    if v in groups:
                        continue
                    groups[v] = g
                    queue.append(v)

            g += 1

        for a, b in pairs:
            if groups[a] == groups[b]:
                return False

        return True

# a != b, b != c, c != a