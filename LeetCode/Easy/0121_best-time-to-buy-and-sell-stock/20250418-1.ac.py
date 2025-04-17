class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m = prices[0]
        ans = 0

        for i in range(1, len(prices)):
            if m < prices[i]:
                ans = max(ans, prices[i] - m)
            else:
                m = prices[i]

        return ans

# 7 5 1 3 6
# 7 6 3 4 1