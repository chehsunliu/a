class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        mins_l, mins_r = [10005] * len(arrays), [10005] * len(arrays)
        maxs_l, maxs_r = [-10005] * len(arrays), [-10005] * len(arrays)

        min_value, max_value = 10005, -10005
        for i in range(1, len(arrays)):
            min_value = min(min_value, arrays[i - 1][0])
            max_value = max(max_value, arrays[i - 1][-1])
            mins_l[i] = min_value
            maxs_l[i] = max_value

        min_value, max_value = 10005, -10005
        for i in range(len(arrays) - 2, -1, -1):
            min_value = min(min_value, arrays[i + 1][0])
            max_value = max(max_value, arrays[i + 1][-1])
            mins_r[i] = min_value
            maxs_r[i] = max_value

        ans = 0
        for i in range(len(arrays)):
            max_v = max(maxs_l[i], maxs_r[i])
            ans = max(ans, max_v - arrays[i][0])

            min_v = min(mins_l[i], mins_r[i])
            ans = max(ans, arrays[i][-1] - min_v)

        return ans

# 4 5 2
# 1 0 1