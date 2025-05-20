class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        pairs = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if lower <= nums[i] + nums[j] <= upper:
                    pairs += 1
        return pairs