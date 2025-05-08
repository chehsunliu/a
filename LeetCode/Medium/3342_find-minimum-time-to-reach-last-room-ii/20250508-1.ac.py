class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        ts = [[None for _ in range(len(moveTime[0]))] for _ in range(len(moveTime))]

        queue = []
        heapq.heappush(queue, (0, 0, 0, 0))

        ts[0][0] = 0
        while queue:
            t, t_offset, i, j = heapq.heappop(queue)
            if t > ts[i][j]:
                continue

            ps = [
                (i + 1, j),
                (i, j + 1),
                (i - 1, j),
                (i, j - 1),
            ]
            for i2, j2 in ps:
                if i2 < 0 or j2 < 0 or i2 >= len(moveTime) or j2 >= len(moveTime[0]):
                    continue

                t2 = max(t, moveTime[i2][j2]) + 1 + t_offset
                if ts[i2][j2] is not None and t2 >= ts[i2][j2]:
                    continue

                ts[i2][j2] = t2
                heapq.heappush(queue, (t2, 1 - t_offset, i2, j2))

        return ts[-1][-1]

# 27 85
# 22 53