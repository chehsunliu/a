class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        mp1, mp2 = {}, {}
        for n1, n2 in connections:
            mp1[n1] = mp1.get(n1, []) + [n2]
            mp2[n2] = mp2.get(n2, []) + [n1]

        count = 0
        visited = [False for _ in range(n)]
        queue = deque()
        queue.append(0)

        while queue:
            i = queue.popleft()
            visited[i] = True

            if i in mp1:
                for j in mp1[i]:
                    if visited[j]:
                        continue
                    queue.append(j)
                    count += 1

            if i in mp2:
                for j in mp2[i]:
                    if visited[j]:
                        continue
                    queue.append(j)

        return count