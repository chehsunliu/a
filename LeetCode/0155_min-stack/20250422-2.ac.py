import heapq


class MinStack:

    def __init__(self):
        self._s1 = []
        self._s2 = []

    def push(self, val: int) -> None:
        self._s1.append(val)
        self._s2.append(val if len(self._s2) == 0 else min(self._s2[-1], val))

    def pop(self) -> None:
        self._s1.pop()
        self._s2.pop()

    def top(self) -> int:
        return self._s1[-1]

    def getMin(self) -> int:
        return self._s2[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()