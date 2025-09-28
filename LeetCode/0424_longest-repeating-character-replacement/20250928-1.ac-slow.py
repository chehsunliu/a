class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        for i in range(26):
            counts[chr(ord("A") + i)] = 0

        def f(counts: dict[str, int]) -> tuple[int, int]:
            c1, c2 = 0, 0
            for v in counts.values():
                if v > c1:
                    c1, c2 = v, c1 + c2
                else:
                    c2 += v
            return c1, c2

        ans = 0
        l, r = 0, 0
        while r < len(s):
            counts[s[r]] += 1
            r += 1

            while True:
                c1, c2 = f(counts)
                if c2 <= k:
                    break

                counts[s[l]] -= 1
                l += 1

            ans = max(ans, r - l)

        return ans


"""
AABABBA
  ^ ^
"""