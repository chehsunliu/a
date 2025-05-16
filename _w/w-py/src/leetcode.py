class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        edges = {}
        for c1, c2, p in flights:
            if c1 not in edges:
                edges[c1] = []
            edges[c1].append((c2, p))

        queue = [(0, src, 0)]
        ps = [None for _ in range(n)]
        ps[src] = 0

        while queue:
            steps, u, p = heapq.heappop(queue)

            if steps + 1 >= k + 2:
                continue

            for v, p_from_u_to_v in edges.get(u, []):
                if ps[v] is not None and p + p_from_u_to_v >= ps[v]:
                    continue

                ps[v] = p + p_from_u_to_v
                heapq.heappush(queue, (steps + 1, v, ps[v]))

        return -1 if ps[dst] is None else ps[dst]


# 1 -> 2 -> 3 -> 4
#   50   50   50
# 1 ------> 3 -> 4
#   120       50
#
#   0
#  / \
# 1 - 2 - 3