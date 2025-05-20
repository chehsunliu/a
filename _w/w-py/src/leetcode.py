class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        groups = [None for _ in range(len(graph))]

        for i in range(len(groups)):
            if groups[i] is not None:
                continue
            queue = deque()
            queue.append(i)
            groups[i] = 0
            while queue:
                u = queue.popleft()
                for v in graph[u]:
                    if groups[v] is not None and groups[v] != 1 - groups[u]:
                        return False

                    if groups[v] is not None:
                        continue

                    groups[v] = 1 - groups[u]
                    queue.append(v)

        return True


#
#  0   1 2 3 4
#   \ / \ \|/
#    5   6 7
#