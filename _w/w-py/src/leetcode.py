class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])

        ans = []
        for i in range(m):
            if i + k > m:
                break

            ans0 = []
            for j in range(n):
                if j + k > n:
                    break

                vs = set()
                for r in range(i, i + k):
                    for c in range(j, j + k):
                        vs.add(grid[r][c])

                vl = list(sorted(vs))
                z = None
                for ii in range(1, len(vl)):
                    if z is None:
                        z = abs(vl[ii] - vl[ii - 1])
                    else:
                        z = min(z, abs(vl[ii] - vl[ii - 1]))

                ans0.append(z if z is not None else 0)
            ans.append(ans0)

        return ans

# 1 -2 3
# 2 3 5
#
# 1 * 2