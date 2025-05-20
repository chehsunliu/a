class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums = sorted(nums)

        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k - 1]:
                continue

            for v1, v2 in search(nums, k + 1, -nums[k]):
                ans.add((nums[k], v1, v2))

        return [list(v) for v in ans]


def search(nums: list[int], i: int, target: int):
    l, r = i, len(nums) - 1

    while l < r:
        m = nums[l] + nums[r]
        if m > target:
            r -= 1
        elif m < target:
            l += 1
        else:
            yield nums[l], nums[r]

            l += 1
            r -= 1
