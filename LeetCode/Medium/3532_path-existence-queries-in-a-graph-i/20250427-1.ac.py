class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        g = 0

        groups = [0 for _ in nums]
        for i in range(1, len(nums)):
            assert nums[i] >= nums[i - 1]
            if nums[i] - nums[i - 1] <= maxDiff:
                groups[i] = groups[i - 1]
            else:
                g += 1
                groups[i] = g

        ans = []
        for u, v in queries:
            ans.append(groups[u] == groups[v])
        return ans

# 1 2 3 4 6 9 10 11 15, maxDiff = 2
# [1 2 3 4 6] [9 10 11] [15]©leetcode