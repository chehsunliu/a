class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        counts = {}

        ans = 0
        l = 0
        for r in range(len(s)):
            counts[s[r]] = counts.get(s[r], 0) + 1
            if len(counts) <= 2:
                ans = max(ans, r - l + 1)
                continue

            while len(counts) > 2:
                counts[s[l]] -= 1
                if counts[s[l]] == 0:
                    del counts[s[l]]
                l += 1

        return ans