import bisect


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums = sorted(nums)
        ans = 0

        for k in range(len(nums) - 1, 1, -1):
            i, j = 0, k - 1

            while i < j:
                if nums[i] + nums[j] > nums[k]:
                    ans += j - i
                    j -= 1
                else:
                    i += 1

        return ans


"""
2 3 4 4
i   j k 2
i j k   1
"""