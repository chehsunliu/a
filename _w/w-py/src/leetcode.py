class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        count = 0

        for i in range(len(nums)):
            base_score = 0
            for j in range(i, len(nums)):
                base_score += nums[j]
                count += base_score * (j - i + 1) < k

        return count
