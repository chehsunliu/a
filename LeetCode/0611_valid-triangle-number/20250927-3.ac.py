import bisect


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums = sorted(nums)
        ans = 0

        for i in range(len(nums) - 1):
            k = bisect.bisect_right(nums, nums[i] + nums[i + 1] - 1, lo=i + 2)

            for j in range(i + 1, len(nums)):
                while k < len(nums) and nums[i] + nums[j] > nums[k]:
                    k += 1

                if k - j - 1 <= 0:
                    continue

                if k < len(nums):
                    ans += k - j - 1
                else:
                    ans += (k - j - 1) * (len(nums) - j) // 2
                    break

        return ans


"""
3 4 5 6 6 7 8
^ ^       *
^   ^       *
"""