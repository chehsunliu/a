class Solution:
    def largestTriangleArea(self, points: List[List[int]]) -> float:
        ans = 0

        def calculate_area(p0: list[int], p1: list[int], p2: list[int]) -> int:
            a = 0
            a += p0[0] * (p1[1] - p2[1])
            a += p1[0] * (p2[1] - p0[1])
            a += p2[0] * (p0[1] - p1[1])
            return abs(a) / 2

        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                for k in range(j + 1, len(points)):
                    area = calculate_area(points[i], points[j], points[k])
                    ans = max(ans, area)

        return ans


"""
0,0 0,2 2,0

1/2 0(2-0) 0(0-0) 2(0-2)
"""
