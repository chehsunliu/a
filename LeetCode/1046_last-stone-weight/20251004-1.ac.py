class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        ws = [-w for w in stones]
        heapq.heapify(ws)

        while len(ws) >= 2:
            w1 = -heapq.heappop(ws)
            w2 = -heapq.heappop(ws)
            if w1 != w2:
                heapq.heappush(ws, -abs(w1 - w2))

        return -ws[0] if ws else 0