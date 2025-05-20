class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ans = 0
        counts = {0: 1}
        s = 0

        for v in nums:
            s += v
            if s - k in counts:
                ans += counts[s - k]
            counts[s] = counts.get(s, 0) + 1

        return ans


# 1 5 2 4 2

# 0:1
# 2:3 = 0:3 - 0:1
# 3:4 = 0:4 - 0:2

#1 6 8 12 14
#-5 0 2 6 8