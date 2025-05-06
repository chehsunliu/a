class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if not points:
            return 0

        points = sorted(points, key=lambda x: x[1])
        count = 1

        end = points[0][1]
        for p in points:
            if p[0] <= end:
                continue

            end = p[1]
            count += 1

        return count

# 1---------5
#   2-3 3-4