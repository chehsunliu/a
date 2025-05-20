class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        ans = v = sum(nums[:k])
        for i in range(k, len(nums)):
            v = v + nums[i] - nums[i - k]
            ans = max(ans, v)

        return ans / k