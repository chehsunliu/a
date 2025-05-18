class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        mapping = {}
        for i in range(len(keyboard)):
            mapping[keyboard[i]] = i

        ans, i = 0, 0
        for c in word:
            j = mapping[c]
            ans += abs(j - i)
            i = j

        return ans
