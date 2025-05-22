class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        queries = sorted(queries)
        hp = []
        ops, j = 0, 0
        delta = [0] * (len(nums) + 1)

        for i, num in enumerate(nums):
            ops += delta[i]
            while j < len(queries) and queries[j][0] == i:
                heapq.heappush(hp, -queries[j][1])
                j += 1
            while ops < num and hp and (-hp[0]) >= i:
                ops += 1
                delta[-heapq.heappop(hp) + 1] -= 1
            if ops < num:
                return -1

        return len(hp)

#  2  0  2
# +2 +1
#       -1 -2
#  2  3  2  0

# 1 1 1 1
#
# 0 2
# 1 3
# 1 3
# 1 2

# 1 1 4 3 1
#
# 0 1
# 0 2
# 2 5
# 2 4
