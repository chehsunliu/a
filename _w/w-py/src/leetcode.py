class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        counts1, counts2 = {}, {}

        for c in word1:
            counts1[c] = counts1.get(c, 0) + 1
        for c in word2:
            counts2[c] = counts2.get(c, 0) + 1

        if set(counts1.keys()) != set(counts2.keys()):
            return False

        return sorted(counts1.values()) == sorted(counts2.values())

        # aacabb
        # bbcbaa
        # abbcba

        # a:3 b:2 c:1
        # a:2 b:3 c:1