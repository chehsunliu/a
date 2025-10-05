class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hs = []
        for x, y in points:
            heapq.heappush(hs, (x ** 2 + y ** 2, [x, y]))

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(hs)[1])

        return ans
