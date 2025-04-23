class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups = {}
        mx = 0

        for v in range(1, n + 1):
            s = 0
            while v > 0:
                s += v % 10
                v //= 10
            groups[s] = groups.get(s, 0) + 1
            mx = max(mx, groups[s])

        count = 0
        for v in groups.values():
            if v == mx:
                count += 1

        return count