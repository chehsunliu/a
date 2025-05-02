class Solution:
    def reverseWords(self, s: str) -> str:
        words = [word for word in s.split(" ") if len(word) > 0]
        return " ".join(reversed(words))