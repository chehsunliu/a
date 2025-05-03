class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        l_sums = [0] * len(nums)
        r_sums = [0] * len(nums)

        for i in range(1, len(nums)):
            l_sums[i] = l_sums[i - 1] + nums[i - 1]
        for i in range(len(nums) - 2, -1, -1):
            r_sums[i] = r_sums[i + 1] + nums[i + 1]

        for i in range(len(nums)):
            if l_sums[i] == r_sums[i]:
                return i

        return -1