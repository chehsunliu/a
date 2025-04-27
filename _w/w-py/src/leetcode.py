class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        ans = 0

        def f(index: int, x: int):
            nonlocal ans
            for i in range(index, len(nums)):
                ans += x ^ nums[i]
                f(i + 1, x ^ nums[i])

        f(0, 0)
        return ans