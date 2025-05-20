class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        impossible_ans = len(nums) + 1
        ans = impossible_ans

        l, r = 0, 0

        s = 0
        while r < len(nums):
            s += nums[r]
            r += 1

            if s >= target:
                ans = min(ans, r - l)

                while True:
                    s -= nums[l]
                    l += 1

                    if s >= target:
                        ans = min(ans, r - l)
                    else:
                        break

        return ans if ans != impossible_ans else 0