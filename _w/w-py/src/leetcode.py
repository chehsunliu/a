class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        def f(day_buy: int):
            max_profit = 0

            for day_sell in range(day_buy + 1, len(prices)):
                if prices[day_buy] >= prices[day_sell]:
                    continue

                profit = prices[day_sell] - prices[day_buy]
                max_profit = max(max_profit, profit)
                for next_day_buy in range(day_sell + 1, len(prices)):
                    max_profit = max(max_profit, profit + f(next_day_buy))

            return max_profit

        return max([f(day_buy) for day_buy in range(len(prices))])
