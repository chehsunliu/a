class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs.sort(key=lambda p: (p[0], p[1]))

        dp = [1] * len(pairs)

        for i in range(len(pairs) - 2, -1, -1):
            a, b = pairs[i]
            j = bisect.bisect_left(pairs, [b + 1, -10000], lo=i + 1)
            if j < len(pairs):
                dp[i] = max(dp[i], dp[j] + 1)
            dp[i] = max(dp[i], dp[i + 1])

        return max(dp)