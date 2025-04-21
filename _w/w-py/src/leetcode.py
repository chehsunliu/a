class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = ""
        l1, l2 = 0, 0

        while l1 + l2 < len(word1) + len(word2):
            if l1 < len(word1) and l2 < len(word2):
                s += word1[l1] + word2[l2]
                l1 += 1
                l2 += 1
            elif l1 < len(word1):
                s += word1[l1:]
                break
            else:
                s += word2[l2:]
                break

        return s