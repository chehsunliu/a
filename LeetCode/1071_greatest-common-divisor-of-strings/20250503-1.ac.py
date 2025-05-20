class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str2) > len(str1):
            str1, str2 = str2, str1

        ans = ""

        for j in range(len(str2)):
            s = str2[:j + 1]

            if len(str1) % len(s) != 0 or len(str2) % len(s) != 0:
                continue

            if str1 != s * (len(str1) // len(s)) or str2 != s * (len(str2) // len(s)):
                continue

            ans = s

        return ans