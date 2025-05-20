class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        counts = {}
        for c in s:
            counts[c] = counts.get(c, 0) + 1

        if len(s) % 2 == 0:
            for count in counts.values():
                if count % 2 == 1:
                    return False

            return True

        count_odds = sum([count % 2 == 1 for count in counts.values()])
        return count_odds == 1