class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        counts = {}
        for v in answers:
            if v not in counts:
                counts[v] = 0
            counts[v] += 1

        ans = 0
        for k, count in counts.items():
            ans += (1 + (count - 1) // (k + 1)) * (k + 1)
        return ans