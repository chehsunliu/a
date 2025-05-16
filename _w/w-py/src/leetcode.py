class Solution:
    def getWordsInLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        hde1 = calcuate_hamming_distance_equals_one(words=words, groups=groups)

        dp = [1 for _ in range(len(words))]
        path = [None for _ in range(len(words))]
        best_len, best_index = 1, 0

        for i in range(len(words)):
            for j in range(0, i):
                if groups[j] == groups[i] or not hde1[j][i]:
                    continue

                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    path[i] = j

            if dp[i] >= best_len:
                best_len = dp[i]
                best_index = i

        ans = []
        index = best_index
        while index is not None:
            ans.append(words[index])
            index = path[index]
        return list(reversed(ans))


def calcuate_hamming_distance_equals_one(words: list[str], groups: list[str]) -> list[list[bool]]:
    results = [[False for _ in range(len(words))] for _ in range(len(words))]
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if len(words[i]) != len(words[j]):
                continue

            count = 0
            for k in range(len(words[i])):
                count += words[i][k] != words[j][k]

            if count != 1:
                continue

            results[i][j] = results[j][i] = True
    return results