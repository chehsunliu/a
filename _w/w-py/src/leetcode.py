class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        probs = {}
        for i in range(len(edges)):
            u, v = edges[i]
            if u not in probs:
                probs[u] = []
            if v not in probs:
                probs[v] = []

            probs[u].append((v, succProb[i]))
            probs[v].append((u, succProb[i]))

        ps = [0.0 for _ in range(n)]
        ps[start_node] = 1.0
        queue = [(-1.0, start_node)]

        while queue:
            _, u = heapq.heappop(queue)

            for v, p in probs.get(u, []):
                if ps[v] is not None and ps[v] >= ps[u] * p:
                    continue

                ps[v] = ps[u] * p
                heapq.heappush(queue, (-ps[v], v))

        return ps[end_node]