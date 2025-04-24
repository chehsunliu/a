class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l <= r:
            m = (l + r) // 2
            h_actual = f(piles, m)
            if h_actual <= h:
                r = m - 1
            else:
                l = m + 1

        return l

# l m r
#         r -> h_a < h
# h_a > h <- l


def f(piles: list[int], k: int) -> int:
    h = 0
    for pile in piles:
        h += pile // k + (pile % k != 0)
    return h
