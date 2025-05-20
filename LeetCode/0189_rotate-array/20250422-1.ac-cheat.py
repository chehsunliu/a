class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k %= len(nums)
        rv(nums, 0, len(nums) - k - 1)
        rv(nums, len(nums) - k, len(nums) - 1)
        rv(nums, 0, len(nums) - 1)


def rv(nums: list[int], l: int, r: int):
    while l < r:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1
        r -= 1

# 4 3 2 1 7 6 5
# 5 6 7 1 2 3 4