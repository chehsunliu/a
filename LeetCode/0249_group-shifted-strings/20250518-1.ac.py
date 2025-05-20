class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        ans = {}

        for word in strings:
            v = 0
            offset = ord(word[0]) - ord('a')
            for c in word:
                v = 26 * v + (ord(c) - ord('a') + 26 - offset) % 26

            k = len(word), v
            if k not in ans:
                ans[k] = []
            ans[k].append(word)

        return list(ans.values())