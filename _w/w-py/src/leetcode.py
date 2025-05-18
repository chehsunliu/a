class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        l = 0
        cs = set()
        ans = 0
        for r in range(len(s)):
            if len(cs) < k and s[r] not in cs:
                cs.add(s[r])
                if len(cs) == k:
                    ans += 1
                continue

            while len(cs) >= k or s[r] in cs:
                cs.remove(s[l])
                l += 1

            cs.add(s[r])
            if len(cs) == k:
                ans += 1

        return ans
