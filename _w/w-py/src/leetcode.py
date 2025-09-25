class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mem = dict()

        for i, v in enumerate(nums):
            if target - v in mem:
                return [mem[target - v], i]

            mem[v] = i

        assert False
