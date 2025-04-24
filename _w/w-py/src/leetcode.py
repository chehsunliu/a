class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i = search_v(matrix, target)

        l, r = 0, len(matrix[i]) - 1

        while l <= r:
            m = (l + r) // 2
            if matrix[i][m] == target:
                return True
            elif matrix[i][m] < target:
                l = m + 1
            else:
                r = m - 1

        return False


def search_v(matrix: list[list[int]], target: int):
    l, r = 0, len(matrix) - 1

    while l <= r:
        m = (l + r) // 2
        if matrix[m][0] == target:
            return m
        elif matrix[m][0] < target:
            l = m + 1
        else:
            r = m - 1

    return r