class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ds = [(x * x + y * y, [x, y]) for x, y in points]
        heapq.heapify(ds)
        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(ds)[1])
        return ans