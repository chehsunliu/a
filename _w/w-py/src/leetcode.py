class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        while True:
            rs = set([*fh(board), *fv(board)])
            if len(rs) == 0:
                break
            apply(board, rs)
            # debug(board)
        return board


def debug(board: list[list[int]]):
    for i in range(len(board)):
        ss = ["%3d" % board[i][j] for j in range(len(board[0]))]
        print(" ".join(ss))
    print("--")


def apply(board: list[list[int]], rs: set[tuple[int, int]]):
    for i, j in rs:
        board[i][j] = 0

    for j in range(len(board[0])):
        l = r = len(board) - 1
        while l >= 0 and r >= 0:
            if board[r][j] != 0:
                r -= 1
                continue

            if l >= r or board[l][j] == 0:
                l -= 1
                continue

            board[l][j], board[r][j] = board[r][j], board[l][j]


def fh(board: list[list[int]]):
    results = []
    for i in range(len(board)):
        j_prev = 0
        for j in range(len(board[0])):
            if j == 0:
                continue

            if board[i][j_prev] == board[i][j] and board[i][j] != 0:
                if j - j_prev + 1 == 3:
                    for j2 in range(j_prev, j + 1):
                        results.append((i, j2))
                elif j - j_prev + 1 > 3:
                    results.append((i, j))
            else:
                j_prev = j
    return results


def fv(board: list[list[int]]):
    results = []
    for j in range(len(board[0])):
        i_prev = 0
        for i in range(len(board)):
            if i == 0:
                continue

            if board[i_prev][j] == board[i][j] and board[i][j] != 0:
                if i - i_prev + 1 == 3:
                    for i2 in range(i_prev, i + 1):
                        results.append((i2, j))
                elif i - i_prev + 1 > 3:
                    results.append((i, j))
            else:
                i_prev = i
    return results


# [110, 5,   112, 113, 114],
# [210, 211, 5,   213, 214],
# [310, 311, 3,   313, 314],
# [410, 411, 412, 5,   414],
# [5,   1,   512, 3,   3],
# [610, 4,   1,   613, 614],
# [710, 0,   2,   713, 714],
# [810, 0,   2,   1,   1],
# [1,   0,   0,   0,   0],
# [4,   1,   4,   4,   1014]
