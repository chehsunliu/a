class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def f(index: int, arr: list[int]):
            nonlocal ans

            if index >= len(nums):
                ans.append(arr[:])
                return

            arr.append(nums[index])
            f(index + 1, arr)
            arr.pop()
            f(index + 1, arr)

        f(0, [])
        return ans