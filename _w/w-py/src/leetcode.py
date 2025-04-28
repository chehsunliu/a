class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0

        def f(day_buy: int, profit: int):
            nonlocal ans

            for day_sell in range(day_buy + 1, len(prices)):
                if prices[day_buy] >= prices[day_sell]:
                    continue

                ans = max(ans, profit + prices[day_sell] - prices[day_buy])
                for next_day_buy in range(day_sell + 1, len(prices)):
                    f(next_day_buy, profit + prices[day_sell] - prices[day_buy])

        for day_buy in range(len(prices)):
            f(day_buy, 0)

        return ans
