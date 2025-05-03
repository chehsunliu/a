class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        counts = {}
        for v in arr:
            counts[v] = counts.get(v, 0) + 1

        counts2 = {}
        for v in counts.values():
            counts2[v] = counts2.get(v, 0) + 1

        return len([v for v in counts2.values() if v > 1]) == 0