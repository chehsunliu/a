class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        ans, empty = 0, 0

        while numBottles:
            ans += numBottles
            empty += numBottles

            numBottles = empty // numExchange
            empty %= numExchange

        return ans