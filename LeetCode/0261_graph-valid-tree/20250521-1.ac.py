class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        neighbors = [[] for _ in range(n)]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        parents = [None for _ in range(n)]

        queue = deque()
        queue.append(0)

        while queue:
            u = queue.popleft()

            for v in neighbors[u]:
                if parents[u] is not None and v == parents[u]:
                    continue

                if parents[v] is not None:
                    return False

                parents[v] = u
                queue.append(v)

        return len([p for p in parents if p is None]) == 1
