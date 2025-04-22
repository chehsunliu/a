import heapq


class MinStack:

    def __init__(self):
        self._storage = []
        self._h = []

    def push(self, val: int) -> None:
        self._storage.append(val)
        heapq.heappush(self._h, val)

    def pop(self) -> None:
        val = self._storage.pop()

        tmp = []
        while self._h[0] != val:
            tmp.append(heapq.heappop(self._h))

        heapq.heappop(self._h)

        while tmp:
            heapq.heappush(self._h, tmp.pop())

    def top(self) -> int:
        return self._storage[-1]

    def getMin(self) -> int:
        return self._h[0]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()