class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        dp = [[0 for _ in range(len(s2) + 1)] for _ in range(len(s1) + 1)]

        dp[1][0] = ord(s1[0])
        for i1 in range(2, len(s1) + 1):
            dp[i1][0] = dp[i1 - 1][0] + ord(s1[i1 - 1])
        dp[0][1] = ord(s2[0])
        for i2 in range(2, len(s2) + 1):
            dp[0][i2] = dp[0][i2 - 1] + ord(s2[i2 - 1])

        for i1 in range(1, len(s1) + 1):
            for i2 in range(1, len(s2) + 1):
                v1 = dp[i1 - 1][i2] + ord(s1[i1 - 1])

                if s1[i1 - 1] == s2[i2 - 1]:
                    v2 = dp[i1 - 1][i2 - 1]
                else:
                    v2 = dp[i1][i2 - 1] + ord(s2[i2 - 1])

                dp[i1][i2] = min(v1, v2)


        return dp[len(s1)][len(s2)]

"""
delete
  ^^ ^
leet
^^^
"""