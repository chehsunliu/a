class Solution:
    def numSimilarGroups(self, strs: List[str]) -> int:
        strs = list(set(strs))
        edges = {s: [] for s in strs}

        for i in range(len(strs)):
            for j in range(i + 1, len(strs)):
                s1 = strs[i]
                s2 = strs[j]
                diffs = []
                for k in range(len(s1)):
                    if s1[k] != s2[k]:
                        diffs.append(k)
                if len(diffs) != 2:
                    continue
                k1, k2 = diffs
                if s1[k1] == s2[k2] and s1[k2] == s2[k1]:
                    edges[s1].append(s2)
                    edges[s2].append(s1)

        group = 0
        groups = {}

        for s in strs:
            if s in groups:
                continue

            queue = deque()
            queue.append(s)
            groups[s] = group

            while queue:
                u = queue.popleft()

                for v in edges[u]:
                    if v in groups:
                        continue

                    groups[v] = group
                    queue.append(v)

            group += 1

        return group
