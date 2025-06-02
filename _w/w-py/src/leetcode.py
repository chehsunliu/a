class Solution:
    def numSimilarGroups(self, strs: List[str]) -> int:
        words = set(strs)
        group = 0
        groups = {}

        for s in words:
            if s in groups:
                continue

            queue = deque()
            queue.append(s)

            groups[s] = group

            while queue:
                u = queue.popleft()

                for i in range(len(u)):
                    for j in range(i + 1, len(u)):
                        v = u[:i] + u[j] + u[i + 1:j] + u[i] + u[j + 1:]
                        if v not in words or v in groups:
                            continue

                        groups[v] = group
                        queue.append(v)

            group += 1

        return group