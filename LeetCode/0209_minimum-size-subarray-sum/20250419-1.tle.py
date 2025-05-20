class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = len(nums) + 1
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                s = sum(nums[i:j + 1])
                if s >= target:
                    ans = min(ans, j - i + 1)

        return ans if ans != len(nums) + 1 else 0