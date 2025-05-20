class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_counts, s2_counts = {}, {}

        for i in range(len(s1)):
            s1_counts[s1[i]] = s1_counts.get(s1[i], 0) + 1
            s2_counts[s2[i]] = s2_counts.get(s2[i], 0) + 1

        if s1_counts == s2_counts:
            return True

        l, r = 0, len(s1)
        while r < len(s2):
            s2_counts[s2[r]] = s2_counts.get(s2[r], 0) + 1
            s2_counts[s2[l]] -= 1
            if s2_counts[s2[l]] == 0:
                del s2_counts[s2[l]]

            if s1_counts == s2_counts:
                return True

            l += 1
            r += 1

        return False
