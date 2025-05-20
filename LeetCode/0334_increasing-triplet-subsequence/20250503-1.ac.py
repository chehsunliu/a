class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        min_arr = [sys.maxsize] * len(nums)
        for i in range(1, len(nums)):
            min_arr[i] = min(min_arr[i - 1], nums[i - 1])

        max_arr = [-sys.maxsize] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            max_arr[i] = max(max_arr[i + 1], nums[i + 1])

        for i in range(1, len(nums) - 1):
            if min_arr[i] < nums[i] < max_arr[i]:
                return True

        return False