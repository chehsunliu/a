class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals)

        dp = [1] * (len(intervals) + 1)

        for i in range(len(intervals) - 1, -1, -1):
            s, e = intervals[i]
            j = bisect.bisect_left(intervals, e, lo=i + 1, key=lambda x: x[0])

            if j >= len(intervals):
                dp[i] = dp[i + 1]
            else:
                dp[i] = max(dp[j] + 1, dp[i + 1])

        return len(intervals) - dp[0]

# 3 8 5 9
# 1 3 4 5
#   1 2 1

# 2 3 3 4
# 1 1 2 3
# 3 2 2 1
