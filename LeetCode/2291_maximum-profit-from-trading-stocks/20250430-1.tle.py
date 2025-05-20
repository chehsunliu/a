from typing import NamedTuple


class Stock(NamedTuple):
    cost: int
    profit: int


class Solution:
    def maximumProfit(self, present: List[int], future: List[int], budget: int) -> int:
        stocks = [Stock(cost=p, profit=f - p) for p, f in zip(present, future) if f > p]
        stocks = sorted(stocks, key=lambda stock: stock.cost)

        ans = 0

        def f(index: int, cost: int, profit: int):
            nonlocal ans, stocks

            if cost <= budget:
                ans = max(ans, profit)
            else:
                return

            if index >= len(stocks):
                return


            stock = stocks[index]
            f(index + 1, cost + stock.cost, profit + stock.profit)
            f(index + 1, cost, profit)

        f(0, 0, 0)
        return ans