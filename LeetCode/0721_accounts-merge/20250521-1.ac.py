class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        labels = {}
        edges = {}
        nodes = set()
        for items in accounts:
            name, emails = items[0], items[1:]

            for i in range(1, len(emails)):
                e1, e2 = emails[i - 1], emails[i]
                if e1 not in edges:
                    edges[e1] = []
                if e2 not in edges:
                    edges[e2] = []
                edges[e1].append(e2)
                edges[e2].append(e1)

            for e in emails:
                labels[e] = name
                nodes.add(e)

        visited = set()
        groups = []
        for email in nodes:
            if email in visited:
                continue

            queue = deque()
            queue.append(email)
            visited.add(email)

            group = []
            group.append(email)

            while queue:
                u = queue.popleft()
                for v in edges.get(u, []):
                    if v in visited:
                        continue
                    visited.add(v)
                    group.append(v)
                    queue.append(v)

            groups.append([labels[email]] + sorted(group))

        return groups
