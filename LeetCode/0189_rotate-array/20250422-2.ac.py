class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k %= len(nums)

        tmp = nums[len(nums) - k:len(nums)]
        for i in range(len(nums) - 1, k - 1, -1):
            nums[i] = nums[i - k]
        for i in range(k):
            nums[i] = tmp[i]

# 1 2 3 4 5 6 7, k = 3
# 5 6 7 1 2 3 4