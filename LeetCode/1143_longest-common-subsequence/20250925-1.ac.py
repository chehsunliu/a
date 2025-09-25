from functools import cache


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        l1, l2 = len(text1) + 1, len(text2) + 1
        dp = [[0] * l2 for _ in range(l1)]

        for i1 in range(1, l1):
            for i2 in range(1, l2):
                s1, s2 = text1[i1 - 1], text2[i2 - 1]
                if s1 == s2:
                    dp[i1][i2] = 1 + dp[i1 - 1][i2 - 1]
                else:
                    dp[i1][i2] = max(dp[i1 - 1][i2], dp[i1][i2 - 1])

        return dp[-1][-1]


"""
iterative form:

f(x, y) = 1 + f(x - 1, y - 1)             | s[x] == s[y]
        = max{ f(x - 1, y), f(x, y - 1) } | s[x] != s[y]
        = 0                               | x < 0 or y < 0

recursive form:

f(x, y) = 1 + f(x + 1, y + 1)             | s[x] == s[y]
        = max{ f(x + 1, y), f(x, y + 1) } | s[x] != s[y]
        = 0                               | x or y is invalid

"""