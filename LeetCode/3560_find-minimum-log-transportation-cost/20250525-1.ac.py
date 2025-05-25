class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        if n <= k and m <= k:
            return 0

        ans = 0
        if n > k:
            ans += f(n, k)
        if m > k:
            ans += f(m, k)
        return ans


def f(x: int, k: int) -> int:
    return (x - k) * k