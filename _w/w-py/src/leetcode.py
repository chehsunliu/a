class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        @cache
        def f(i: int, j: int):
            if j >= len(word2):
                return len(word1) - i

            if i >= len(word1):
                return len(word2) - j

            if word1[i] == word2[j]:
                return f(i + 1, j + 1)

            return min(
                f(i, j + 1), # insert
                f(i + 1, j), # delete
                f(i + 1, j + 1), # replace
            ) + 1

        return f(0, 0)