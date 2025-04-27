class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        ans = 0

        def f(index: int, v: int):
            nonlocal ans

            if index >= len(nums):
                ans += v
                return

            f(index + 1, v ^ nums[index])
            f(index + 1, v)

        f(0, 0)

        return ans
