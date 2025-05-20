class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[-1 for _ in range(len(word2))] for _ in range(len(word1))]

        def f(i: int, j: int):
            nonlocal dp

            if i == len(word1) and j == len(word2):
                return 0

            if i == len(word1):
                return len(word2) - j

            if j == len(word2):
                return len(word1) - i

            if dp[i][j] >= 0:
                return dp[i][j]

            # insert
            v = f(i, j + 1) + 1

            # delete
            v = min(v, f(i + 1, j) + 1)

            # replace
            if word1[i] != word2[j]:
                v = min(v, f(i + 1, j + 1) + 1)
            else:
                v = min(v, f(i + 1, j + 1))

            dp[i][j] = v
            return v

        return f(0, 0)