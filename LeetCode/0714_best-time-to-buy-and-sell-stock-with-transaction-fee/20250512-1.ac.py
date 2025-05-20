class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        free = [0 for _ in prices]
        hold = [0 for _ in prices]
        hold[0] = -prices[0]

        for i in range(1, len(prices)):
            free[i] = max(free[i - 1], hold[i - 1] + prices[i] - fee)
            hold[i] = max(hold[i - 1], free[i] - prices[i])

        return max(free[-1], hold[-1])