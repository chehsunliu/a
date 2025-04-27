class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        hs = []

        for v in nums:
            if len(hs) < k:
                heapq.heappush(hs, v)
            else:
                heapq.heappushpop(hs, v)

        return hs[0]