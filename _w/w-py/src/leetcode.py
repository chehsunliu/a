class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        hq = []
        intervals = sorted([(a, b) for a, b in intervals])

        ans = 0
        for iv in intervals:
            if len(hq) > 0 and hq[0] <= iv[0]:
                heapq.heappop(hq)
            heapq.heappush(hq, iv[1])
            ans = max(ans, len(hq))

        return ans

# ----
#   ---
#     ---
#      --
#      ------
#       ---
#         --