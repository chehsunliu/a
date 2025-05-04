class Solution:
    def numEquivDominoPairs(self, dominoes: List[List[int]]) -> int:
        pairs = 0
        counts = {}
        for a, b in dominoes:
            a, b = min(a, b), max(a, b)
            pairs += counts.get((a, b), 0)
            counts[(a, b)] = counts.get((a, b), 0) + 1
        return pairs