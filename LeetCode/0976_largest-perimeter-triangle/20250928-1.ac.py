class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        """
        30 50 55 70 79 80 10000
        ^     ^        ^
        """

        nums = sorted(nums)

        for i in range(len(nums) - 1, 1, -1):
            if nums[i] < nums[i - 1] + nums[i - 2]:
                return nums[i] + nums[i - 1] + nums[i - 2]

        return 0
