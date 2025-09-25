class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        for i in range(1, len(triangle)):
            cols = len(triangle[i])

            for j in range(cols):
                if j - 1 >= 0 and j < cols - 1:
                    v = min(triangle[i - 1][j - 1], triangle[i - 1][j])
                elif j - 1 >= 0:
                    v = triangle[i - 1][j - 1]
                else:
                    v = triangle[i - 1][j]

                triangle[i][j] += v

        return min(triangle[-1])