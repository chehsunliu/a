class Solution:
    def stringShift(self, s: str, shift: List[List[int]]) -> str:
        q = deque()
        for c in s:
            q.append(c)

        for direction, amount in shift:
            if direction == 0:
                for _ in range(amount):
                    q.append(q.popleft())
            else:
                for _ in range(amount):
                    q.appendleft(q.pop())

        ans = ""
        while q:
            ans += q.popleft()
        return ans