class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        ssr = {}
        for row in grid:
            s = ",".join([str(v) for v in row])
            ssr[s] = ssr.get(s, 0) + 1

        ssc = {}
        for j in range(len(grid)):
            s = ",".join([str(grid[i][j]) for i in range(len(grid))])
            ssc[s] = ssc.get(s, 0) + 1

        count = 0

        for k, v1 in ssr.items():
            if k not in ssc:
                continue

            v2 = ssc[k]
            count += v1 * v2

        return count
