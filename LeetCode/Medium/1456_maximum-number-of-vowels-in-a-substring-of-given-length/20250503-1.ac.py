class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        ans = v = 0
        vowels = {"a", "e", "i", "o", "u"}
        for i in range(len(s)):
            v += s[i] in vowels
            if i >= k:
                v -= s[i - k] in vowels
            ans = max(ans, v)
        return ans