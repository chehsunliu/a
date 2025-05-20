class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set([c for c in "aeiouAEIOU"])
        s1 = [c for c in s]
        s2 = [c for c in s if c in vowels]
        i = 0
        while len(s2) > 0:
            if s1[i] not in vowels:
                i += 1
                continue

            s1[i] = s2.pop()
            i += 1

        return "".join(s1)