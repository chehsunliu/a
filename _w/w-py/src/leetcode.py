class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums = sorted(nums)
        ans = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                for v1, v2 in search(nums, j + 1, target - nums[i] - nums[j]):
                    ans.append([nums[i], nums[j], v1, v2])

        return ans


def search(nums: list[int], l: int, target: int):
    r = len(nums) - 1
    while l < r:
        m = nums[l] + nums[r]
        if m < target:
            l += 1
        elif m > target:
            r -= 1
        else:
            yield nums[l], nums[r]

            l += 1

            while l < len(nums) and nums[l] == nums[l - 1]:
                l += 1
