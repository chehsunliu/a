class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        edges = {}
        for c1, c2 in zip(s1, s2):
            if c1 not in edges:
                edges[c1] = []
            if c2 not in edges:
                edges[c2] = []
            edges[c1].append(c2)
            edges[c2].append(c1)

        cs = [chr(i + ord('a')) for i in range(26)]

        labels = {}
        label = 0

        for c in cs:
            if c in labels:
                continue

            queue = deque()
            queue.append(c)
            labels[c] = label

            while queue:
                u = queue.popleft()
                for v in edges.get(u, []):
                    if v in labels:
                        continue

                    labels[v] = label
                    queue.append(v)

            label += 1

        smallest = ['z' for _ in range(label)]
        for k, v in labels.items():
            smallest[v] = min(smallest[v], k)

        ans = []
        for c in baseStr:
            ans.append(smallest[labels[c]])

        return "".join(ans)