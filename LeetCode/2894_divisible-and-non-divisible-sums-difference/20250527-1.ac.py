class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        v1 = sum([v for v in range(1, n + 1) if v % m > 0])
        v2 = sum([v for v in range(1, n + 1) if v % m == 0])
        return v1 - v2