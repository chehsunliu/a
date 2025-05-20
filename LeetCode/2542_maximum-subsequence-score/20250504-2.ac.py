class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        nums = sorted(zip(nums1, nums2), key=lambda x: -x[1])
        ans = 0

        acc = 0
        hs = []
        for v1, v2 in nums:
            acc += v1
            heapq.heappush(hs, v1)

            if len(hs) < k:
                continue

            if len(hs) > k:
                v = heapq.heappop(hs)
                acc -= v

            ans = max(ans, acc * v2)

        return ans

# 1 3 3 2
# 2 1 3 4

# 2 3 1 3
# 4 3 2 1