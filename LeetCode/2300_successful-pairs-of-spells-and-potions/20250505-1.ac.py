class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions = sorted(potions)
        ans = []

        for spell in spells:
            l = bisect.bisect_left(potions, success / spell)
            ans.append(len(potions) - l)

        return ans