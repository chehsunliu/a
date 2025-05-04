class SmallestInfiniteSet:

    def __init__(self):
        self.removed_count = 0
        self.removed = set()
        self.backs = []

    def popSmallest(self) -> int:
        if len(self.backs) > 0:
            v = heapq.heappop(self.backs)
            self.removed.add(v)
            return v

        self.removed_count += 1
        self.removed.add(self.removed_count)
        return self.removed_count

    def addBack(self, num: int) -> None:
        if num not in self.removed:
            return

        self.removed.remove(num)
        heapq.heappush(self.backs, num)

# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)