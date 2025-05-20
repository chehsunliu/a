class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        nums_ori = nums
        nums = sorted([(v, i) for i, v in enumerate(nums_ori)])
        ids_i2j = [0 for _ in nums]
        ids_j2i = [0 for _ in nums]
        for j in range(len(nums)):
            ids_i2j[nums[j][1]] = j
            ids_j2i[j] = nums[j][1]
        nums = [v for v, _ in nums]

        g = 0
        groups = [0 for _ in nums]

        for j in range(1, len(nums)):
            if nums[j] - nums[j - 1] <= maxDiff:
                groups[j] = groups[j - 1]
            else:
                g += 1
                groups[j] = g

        ans = []
        # 10^5
        for iu, iv in queries:
            ju, jv = ids_i2j[iu], ids_i2j[iv]
            if groups[ju] != groups[jv]:
                ans.append(-1)
            elif ju == jv:
                ans.append(0)
            elif nums[ju] == nums[jv]:
                ans.append(1)
            else:
                j0, j1 = min(ju, jv), max(ju, jv)

                steps = 0
                while True:
                    v0, v1 = nums[j0], nums[j1]
                    if v1 - v0 == 0:
                        break
                    elif v1 - v0 <= maxDiff:
                        steps += 1
                        break
                    else:
                        target = v0 + maxDiff
                        k = bisect.bisect_right(nums, target, lo=j0)
                        j0 = k - 1
                        steps += 1

                ans.append(steps)
        return ans

#  0  1   2   3   4   5
# 91 92 182 179 127 173 | maxDiff = 51
#  0  1   4   5   3   2
# 91 92 127 173 179 182
# 0-2

# 0 1 2 3 4
# 1 8 3 4 2
# 0 4 2 3 1
# 1 2 3 4 8 | maxDiff = 3
#  0 4 2 3   1
# [1 2 3 4] [8]
# 0-3
# 2-4

# 1 2 5 9 10 | maxDiff = 4
# 1 + (4 * 2 + 1)

# 0 1 2 3  4
# 5 3 1 9 10
# 2 1 0 3  4
# 1 3 5 9 10 | maxDiff = 2
#  2 1 0   3  4
# [1 3 5] [9 10]
# 0-1
# 0-2
# 2-3
# 4-3©leetcode