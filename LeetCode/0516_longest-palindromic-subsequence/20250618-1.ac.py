class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        @cache
        def f(l, r):
            if l == r:
                return 1
            elif l > r:
                return 0

            if s[l] == s[r]:
                return f(l + 1, r - 1) + 2

            v1 = f(l, r - 1)
            v2 = f(l + 1, r)
            return max(v1, v2)

        return f(0, len(s) - 1)