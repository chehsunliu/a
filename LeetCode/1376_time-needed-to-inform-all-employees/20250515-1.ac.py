class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        edges = [[] for _ in range(n)]
        for i in range(len(manager)):
            if i == headID:
                continue

            edges[manager[i]].append(i)

        ts = [None for _ in range(n)]
        q = []

        ts[headID] = 0
        heapq.heappush(q, (0, headID))

        while q:
            _, i = heapq.heappop(q)

            for j in edges[i]:
                if ts[j] is not None and ts[j] <= ts[i] + informTime[i]:
                    continue

                ts[j] = ts[i] + informTime[i]
                heapq.heappush(q, (ts[j], j))

        return max(ts)
