class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_so_far = prices[-1]
        ans = 0

        for i in reversed(range(len(prices) - 1)):
            ans = max(ans, max_so_far - prices[i])
            max_so_far = max(max_so_far, prices[i])

        return ans