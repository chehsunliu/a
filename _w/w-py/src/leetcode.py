class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        hs = [-w for w in stones]
        heapq.heapify(hs)

        while len(hs) > 1:
            w1 = -heapq.heappop(hs)
            w2 = -heapq.heappop(hs)
            if w1 != w2:
                heapq.heappush(hs, -(w1 - w2))

        return -hs[0] if len(hs) > 0 else 0