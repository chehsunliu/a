class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        s2 = "".join(s).split(" ")
        s2 = [c for c in " ".join(reversed(s2))]
        for i in range(len(s)):
            s[i] = s2[i]