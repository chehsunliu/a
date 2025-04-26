class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        s_h, s_v = "", ""
        row_count, col_count = len(grid), len(grid[0])

        for row in grid:
            s_h += "".join(row)

        # O(m * n) = O(10^5)
        for j in range(col_count):
            for i in range(row_count):
                s_v += grid[i][j]

        counts = {}
        index_h = []
        index_v = []

        for i in range(len(s_h)):
            if i + len(pattern) > len(s_h):
                break

            if s_h[i:i + len(pattern)] != pattern:
                continue

            if len(index_h) == 0 or index_h[-1][1] < i:
                index_h.append([i, i + len(pattern)])
            else:
                index_h[-1][1] = i + len(pattern)

        for i, i_stop in index_h:
            for ii in range(i, i_stop):
                r, c = ii // col_count, ii % col_count
                if (r, c) not in counts:
                    counts[(r, c)] = [0, 0]
                counts[(r, c)][0] += 1

        for i in range(len(s_v)):
            if i + len(pattern) > len(s_v):
                break

            if s_v[i:i + len(pattern)] != pattern:
                continue

            if len(index_v) == 0 or index_v[-1][1] < i:
                index_v.append([i, i + len(pattern)])
            else:
                index_v[-1][1] = i + len(pattern)

        for i, i_stop in index_v:
            for ii in range(i, i_stop):
                r, c = ii % row_count, ii // row_count
                if (r, c) not in counts:
                    counts[(r, c)] = [0, 0]
                counts[(r, c)][1] += 1

        ans = 0
        for v1, v2 in counts.values():
            ans += v1 > 0 and v2 > 0

        return ans