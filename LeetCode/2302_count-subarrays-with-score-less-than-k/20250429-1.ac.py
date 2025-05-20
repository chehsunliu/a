class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        count = 0

        l, r = 0, 0
        score = 0
        for r in range(len(nums)):
            base_score = (score // (r - l)) if r > l else 0
            score = (base_score + nums[r]) * (r - l + 1)

            while score >= k:
                count += 1 + (r - 1 - l)
                score = (score // (r - l + 1) - nums[l]) * (r - l)
                l += 1

        while l < len(nums):
            count += 1 + (len(nums) - l - 1)
            l += 1

        return count

# 0 1 2 3 4
# 2 1 4 3 5 | k = 22
# ^         = 2
# ^ ^       = 6
# ^ ^ ^     = 21
# ^ ^ ^ ^   = 40 x -> [0,1-2] -> 1 + 2
#   ^ ^ ^   = 24 x -> [1,2]   -> 1 + 1
#     ^ ^   = 14
#     ^ ^ ^ = 36 x -> [2,3]   -> 1 + 1
#       ^ ^ = 16 - -> [3,4]   -> 1 + 1
#         ^ = 5  - -> [4]     -> 1

# 5 6 7 8
# ^ ^ ^ ^ 1 + (9 - 5 - 1)
#   ^ ^ ^
#     ^ ^
#       ^