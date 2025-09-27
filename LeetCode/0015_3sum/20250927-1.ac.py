class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = set()

        for k in range(2, len(nums)):
            if nums[k] < 0:
                continue

            i, j = 0, k - 1

            while i < j:
                if nums[i] + nums[j] == -nums[k]:
                    ans.add((nums[i], nums[j], nums[k]))
                    i += 1
                    j -= 1
                elif nums[i] + nums[j] > -nums[k]:
                    j -= 1
                else:
                    i += 1

        return list(ans)