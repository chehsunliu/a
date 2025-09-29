class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r0, r1 = 0, len(matrix) - 1

        def f(arr: list[int]) -> bool:
            l, r = 0, len(arr) - 1
            while l <= r:
                m = (l + r) // 2
                if arr[m] == target:
                    return True
                elif arr[m] < target:
                    l = m + 1
                else:
                    r = m - 1
            return False

        while r0 <= r1:
            mr = (r0 + r1) // 2

            if matrix[mr][0] <= target <= matrix[mr][-1]:
                return f(matrix[mr])

            if matrix[mr][-1] < target:
                r0 = mr + 1
            else:
                r1 = mr - 1

        return False