class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = {}

        def f(i1: int, i2: int):
            nonlocal dp

            if i1 < 0 or i2 < 0:
                return 0

            if (i1, i2) in dp:
                return dp[(i1, i2)]

            if text1[i1] == text2[i2]:
                v = 1 + f(i1 - 1, i2 - 1)
            else:
                v = max(f(i1 - 1, i2), f(i1, i2 - 1))

            dp[(i1, i2)] = v
            return v

        return f(len(text1) - 1, len(text2) - 1)