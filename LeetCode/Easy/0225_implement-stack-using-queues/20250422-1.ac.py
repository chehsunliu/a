class MyStack:

    def __init__(self):
        self._q = deque()
        self._top = 0

    def push(self, x: int) -> None:
        self._q.append(x)
        self._top = x

    def pop(self) -> int:
        size = len(self._q)
        for i in range(size - 1):
            v = self._q.popleft()
            self._q.append(v)
            self._top = v
        return self._q.popleft()

    def top(self) -> int:
        return self._top

    def empty(self) -> bool:
        return len(self._q) == 0

# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()