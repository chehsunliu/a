class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        edges = {}
        prices = {}
        for c1, c2, p in flights:
            if c1 not in edges:
                edges[c1] = []
            edges[c1].append(c2)
            prices[(c1, c2)] = p

        queue = deque()
        queue.append((src, 0, 0))
        ans = -1

        while queue:
            u, steps, p = queue.popleft()
            if u == dst:
                if ans < 0:
                    ans = p
                else:
                    ans = min(ans, p)
                continue

            if steps + 1 >= k + 2:
                continue
            if ans >= 0 and p > ans:
                continue

            for v in edges.get(u, []):
                queue.append((v, steps + 1, p + prices[(u, v)]))

        return ans


# 1 -> 2 -> 3 -> 4
#   50   50   50
# 1 ------> 3 -> 4
#   120       50
#
#   0
#  / \
# 1 - 2 - 3