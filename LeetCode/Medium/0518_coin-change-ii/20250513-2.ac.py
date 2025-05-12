class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins = sorted(coins, key=lambda x: -x)
        dp = [[None for _ in range(amount + 1)] for _ in range(len(coins))]

        def f(index: int, value: int):
            if value == 0:
                return 1

            if value < 0:
                return 0

            if index >= len(coins):
                return 0

            if dp[index][value] is not None:
                return dp[index][value]

            count = f(index, value - coins[index]) + f(index + 1, value)
            dp[index][value] = count
            return count

        return f(0, amount)
