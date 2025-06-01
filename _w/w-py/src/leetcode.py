class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        def f(index: int, v1: int, v2: int):
            if index >= len(nums):
                return v1 == v2 == target

            r1 = f(index + 1, v1 * nums[index], v2)
            r2 = f(index + 1, v1, v2 * nums[index])
            return r1 or r2

        return f(0, 1, 1)