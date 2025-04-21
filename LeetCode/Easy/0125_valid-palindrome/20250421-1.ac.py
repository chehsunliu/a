class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = [c for c in s.lower() if c.isalnum()]
        return s1 == list(reversed(s1))