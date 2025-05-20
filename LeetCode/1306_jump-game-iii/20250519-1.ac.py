class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        visited = [False for _ in range(len(arr))]

        queue = deque()
        queue.append(start)

        visited[start] = True

        ans = False
        while queue:
            i = queue.popleft()
            if arr[i] == 0:
                ans = True
                break

            for j in [i + arr[i], i - arr[i]]:
                if j < 0 or j >= len(arr):
                    continue
                if visited[j]:
                    continue
                visited[j] = True
                queue.append(j)

        return ans