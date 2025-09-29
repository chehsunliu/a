class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        def z(k: int) -> int:
            return sum([p // k + (p % k > 0) for p in piles])

        while l <= r:
            m = (l + r) // 2
            hm = z(m)

            if hm == h:
                r = m - 1
            elif hm > h:
                l = m + 1
            else:
                r = m - 1

        return l
