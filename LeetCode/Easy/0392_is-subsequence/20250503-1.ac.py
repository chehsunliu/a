class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l = 0
        for i in range(len(t)):
            if l >= len(s):
                return True
            if s[l] == t[i]:
                l += 1
        return l == len(s)
