class FirstUnique:

    def __init__(self, nums: List[int]):
        self.q = [(t, v) for t, v in enumerate(nums)]
        heapq.heapify(self.q)

        self.t = len(nums)
        self.counts = {v: 0 for v in nums}
        for v in nums:
            self.counts[v] += 1

    def showFirstUnique(self) -> int:
        while len(self.q) > 0 and self.counts[self.q[0][1]] > 1:
            heapq.heappop(self.q)

        return self.q[0][1] if len(self.q) > 0 else -1

    def add(self, value: int) -> None:
        if value in self.counts:
            self.counts[value] += 1
            return

        self.counts[value] = 1
        heapq.heappush(self.q, (self.t, value))
        self.t += 1

# Your FirstUnique object will be instantiated and called as such:
# obj = FirstUnique(nums)
# param_1 = obj.showFirstUnique()
# obj.add(value)