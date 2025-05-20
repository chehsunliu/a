class StockSpanner:

    def __init__(self):
        self._s = []

    def next(self, price: int) -> int:
        count = 1
        while len(self._s) > 0 and self._s[-1][0] <= price:
            _, count_old = self._s.pop()
            count += count_old
        self._s.append((price, count))
        return count

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

# 100,1 85,6
# 1 1 1 2 1 4 6