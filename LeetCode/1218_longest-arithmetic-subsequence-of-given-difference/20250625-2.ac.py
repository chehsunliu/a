class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:
        dp = [1] * len(arr)
        js = {}
        for j, v in enumerate(arr):
            if v not in js:
                js[v] = []
            js[v].append(j)

        for i in range(len(arr) - 2, -1, -1):
            for j in js.get(arr[i] + difference, []):
                if j <= i:
                    continue

                dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)