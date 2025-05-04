class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        ans = 0

        hs1, hs2 = [], []
        i1, i2 = 0, len(costs) - 1
        for _ in range(candidates):
            if i1 > i2:
                break
            elif i1 == i2:
                heapq.heappush(hs1, costs[i1])
                i1 += 1
                break
            heapq.heappush(hs1, costs[i1])
            heapq.heappush(hs2, costs[i2])
            i1 += 1
            i2 -= 1

        sessions = 0
        while sessions < k:
            if hs1 and not hs2:
                ans += heapq.heappop(hs1)
                if i1 <= i2:
                    heapq.heappush(hs1, costs[i1])
                    i1 += 1
            elif not hs1 and hs2:
                ans += heapq.heappop(hs2)
                if i1 <= i2:
                    heapq.heappush(hs2, costs[i2])
                    i2 -= 1

            elif hs1[0] <= hs2[0]:
                ans += heapq.heappop(hs1)
                if i1 <= i2:
                    heapq.heappush(hs1, costs[i1])
                    i1 += 1
            else:
                ans += heapq.heappop(hs2)
                if i1 <= i2:
                    heapq.heappush(hs2, costs[i2])
                    i2 -= 1

            sessions += 1

        return ans


# 0 1 2 3 4 5
#     ^   ^