class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        """
        1 <= x, y <= n
        1 <= buildings.length <= 10^5
        2 <= n <= 10^5
        """
        mx = {}
        my = {}

        bx = sorted(buildings)
        by = sorted(buildings, key=lambda b: (b[1], b[0]))

        for x, y in bx:
            if x not in mx:
                mx[x] = []
            mx[x].append(y)

        for x, y in by:
            if y not in my:
                my[y] = []
            my[y].append(x)

        ans = 0
        for x, ys in mx.items():
            for ii in range(1, len(ys) - 1):
                y = ys[ii]
                if y not in my:
                    continue

                xs = my[y]
                i = bisect.bisect_left(xs, x)
                j = bisect.bisect_right(xs, x)
                if i != j and xs[i] != xs[0] and xs[i] != xs[-1]:
                    ans += 1

        return ans

