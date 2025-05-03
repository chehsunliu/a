class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        v_lookup = {}
        for eq, v in zip(equations, values):
            n1, n2 = eq
            v_lookup[(n1, n2)] = v
            v_lookup[(n2, n1)] = 1 / v

        d_lookup = {}
        for n1, n2 in equations:
            d_lookup[n1] = d_lookup.get(n1, []) + [n2]
            d_lookup[n2] = d_lookup.get(n2, []) + [n1]

        def f(s_src: str, s_dst: str) -> float:
            nonlocal v_lookup, d_lookup

            if s_src not in d_lookup or s_dst not in d_lookup:
                return -1.0

            visited = set()
            queue = deque()
            queue.append((s_src, 1))

            while queue:
                s, v = queue.popleft()
                if s in visited:
                    continue

                visited.add(s)
                if s == s_dst:
                    return v

                for s_next in d_lookup.get(s, []):
                    factor = v_lookup[(s, s_next)]
                    queue.append((s_next, v * factor))

            return -1.0

        return [f(s_src, s_dst) for s_src, s_dst in queries]