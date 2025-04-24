class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        counts = {}
        for v in nums:
            counts[v] = counts.get(v, 0) + 1

        distinct_count = len(counts)

        counts = {}
        l = 0
        ans = 0

        for r in range(len(nums)):
            counts[nums[r]] = counts.get(nums[r], 0) + 1
            if len(counts) < distinct_count:
                continue

            while len(counts) == distinct_count and l <= r:
                ans += len(nums) - r
                counts[nums[l]] -= 1
                if counts[nums[l]] == 0:
                    del counts[nums[l]]
                l += 1

        return ans

#  0 1 2 3 4 5 6 7 8 9
#  1,2,3,4,5,6,2,7,8    o
# (1,2,3,4,5,6,2,7,8,1) o
#    2,3,4,5,6,2,7,8    x
#    2,3,4,5,6,2,7,8,1  o
