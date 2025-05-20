class Solution:
    def maxFreqSum(self, s: str) -> int:
        counts1, counts2 = {}, {}
        m1, m2 = 0, 0
        vowels = {"a", "e", "i", "o", "u"}

        for c in s:
            if c in vowels:
                counts1[c] = counts1.get(c, 0) + 1
                m1 = max(m1, counts1[c])
            else:
                counts2[c] = counts2.get(c, 0) + 1
                m2 = max(m2, counts2[c])

        return m1 + m2