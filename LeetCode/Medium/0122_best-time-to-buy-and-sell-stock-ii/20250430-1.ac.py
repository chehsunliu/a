class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0

        profit = 0

        l = 0
        while l < len(prices):
            found = False
            for r in range(l + 1, len(prices)):
                if prices[r] < prices[r - 1]:
                    profit += prices[r - 1] - prices[l]
                    l = r
                    found = True
                    break
            if not found:
                profit += prices[-1] - prices[l]
                break

        return profit
