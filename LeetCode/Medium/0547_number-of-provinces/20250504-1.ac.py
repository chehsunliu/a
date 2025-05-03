class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        marks = [None for _ in range(n)]

        count = 0
        for i in range(n):
            if marks[i] is not None:
                continue

            count += 1
            queue = deque()
            queue.append(i)

            while queue:
                j = queue.popleft()
                if marks[j] is not None:
                    continue

                marks[j] = count
                for k in range(n):
                    if isConnected[j][k]:
                        queue.append(k)

        return count