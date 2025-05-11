class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        dp = [-1 for _ in prices]

        def f(index: int):
            if index >= len(prices) - 1:
                return 0

            if dp[index] >= 0:
                return dp[index]

            max_revenue = f(index + 1)

            for i in range(index + 1, len(prices)):
                revenue = prices[i] - prices[index] - fee
                if revenue <= 0:
                    continue

                max_revenue = max(max_revenue, revenue + f(i + 1))

            dp[index] = max_revenue
            return max_revenue

        return f(0)
