class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        edges = {
            0: [[] for _ in range(n)],
            1: [[] for _ in range(n)],
        }
        for a, b in redEdges:
            edges[0][a].append(b)
        for a, b in blueEdges:
            edges[1][a].append(b)

        ds = {
            0: [None for _ in range(n)],
            1: [None for _ in range(n)],
        }
        ds[0][0] = 0
        ds[1][0] = 0

        queue = []
        heapq.heappush(queue, (0, 0, 0))
        heapq.heappush(queue, (0, 1, 0))

        while queue:
            d, e_kind, i = heapq.heappop(queue)

            d += 1
            e_kind = 1 - e_kind
            for j in edges[e_kind][i]:
                if ds[e_kind][j] is not None and d >= ds[e_kind][j]:
                    continue
                ds[e_kind][j] = d
                heapq.heappush(queue, (d, e_kind, j))

        ans = [-1 for _ in range(n)]
        for i, vv in enumerate(zip(ds[0], ds[1])):
            v1, v2 = vv
            if v1 is not None and v2 is not None:
                ans[i] = min(v1, v2)
            elif v1 is not None:
                ans[i] = v1
            elif v2 is not None:
                ans[i] = v2
        return ans


#    1
#  r/ \r
#  2   |
#  b\ /
#    3
#   r|
#    4