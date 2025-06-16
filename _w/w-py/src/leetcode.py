class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        dp = [[None for _ in range(3)] for _ in range(len(costs))]

        def f(index: int, color: int):
            if index >= len(costs):
                return 0
            if dp[index][color] is not None:
                return dp[index][color]
            v = min([f(index + 1, c) + costs[index][color] for c in range(3) if c != color])
            dp[index][color] = v
            return v

        return min([f(0, color) for color in range(3)])