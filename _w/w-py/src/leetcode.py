class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts_1 = {}
        for c in s1:
            if c not in counts_1:
                counts_1[c] = 0
            counts_1[c] += 1

        counts_2 = {}
        l = 0
        while l < len(s2):
            if s2[l] in counts_1:
                r = l
                while r < len(s2):
                    if s2[r] in counts_1 and counts_2.get(s2[r], 0) < counts_1[s2[r]]:
                        counts_2[s2[r]] = counts_2.get(s2[r], 0) + 1
                        r += 1

                        if r - l == len(s1):
                            return True

                    elif s2[r] in counts_1:
                        counts_2[s2[l]] -= 1
                        if counts_2[s2[l]] == 0:
                            del counts_2[s2[l]]
                        l += 1

                    else:
                        counts_2 = {}
                        l = r + 1
                        break

            else:
                l += 1

        return False