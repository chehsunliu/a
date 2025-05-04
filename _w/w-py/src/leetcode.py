# 3 0
# 2 1

class Solution:
    def specialGrid(self, N: int) -> List[List[int]]:
        m = pow(2, N)
        if m == 1:
            return [[0]]

        grid = []
        for _ in range(m):
            grid.append([0] * m)

        # 0 - 2^6
        # 0 | 0 3 12 15   48 51 60 63
        # 1 | 1 2 13 14   49 50 61 62
        #   | 4 7 8 11    52 55 56 59
        # 2 | 5 6 9 10    53 54 57 58
        #   | 16 19 28 31 32 35 44 47
        #   | 17 18 29 30 33 34 45 46
        #   | 20 23 24 27 36 39 40 43
        # 3 | 21 22 25 26 37 38 41 42

        def f(m: int, r: int, c: int, v: int):
            nonlocal grid

            if m == 1:
                grid[r][c] = v
                return

            offset = m * m // 4
            f(m // 2, r, c, v)
            f(m // 2, r + m // 2, c, v + offset)
            f(m // 2, r, c + m // 2, v + 3 * offset)
            f(m // 2, r + m // 2, c + m // 2, v + 2 * offset)

        f(pow(2, N), 0, 0, 0)

        todo: mirror
        for i in range(len(grid)):
            grid[i] = list(reversed(grid[i]))

        # debug_grid(grid)
        return grid


def debug_grid(grid: list[list[int]]):
    for i in range(len(grid)):
        print("".join(["%4d" % v for v in grid[i]]))

# 0 - 2^6
# 0 | 0 3 12 15   48 51 60 63
# 1 | 1 2 13 14   49 50 61 62
#   | 4 7 8 11    52 55 56 59
# 2 | 5 6 9 10    53 54 57 58
#   | 16 19 28 31 32 35 44 47
#   | 17 18 29 30 33 34 45 46
#   | 20 23 24 27 36 39 40 43
# 3 | 21 22 25 26 37 38 41 42

# 2 > 0 4 8 12   > 2^2 * 2^2 // 4
# 3 > 0 16 32 48 > 2^3 * 2^3 // 4
#  0  1  4  5
#  2  3  6  7
#  8  9 12 13
# 10 11 14 15