class Solution:
    def isOneEditDistance(self, s: str, t: str) -> bool:
        if s == t:
            return False

        if len(s) + 1 == len(t):
            for i in range(len(t)):
                if s == t[:i] + t[i + 1:]:
                    return True
            return False

        if len(s) == len(t) + 1:
            for i in range(len(s)):
                if t == s[:i] + s[i + 1:]:
                    return True
            return False

        if len(s) == len(t):
            return sum([s[i] != t[i] for i in range(len(s))]) == 1

        return False