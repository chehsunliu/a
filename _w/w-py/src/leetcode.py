class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        met = set()
        l, r = 0, 0
        max_count = 0

        while r < len(s):
            while s[r] in met:
                met.remove(s[l])
                l += 1

            met.add(s[r])
            r += 1
            max_count = max(max_count, r - l)

        return max_count
