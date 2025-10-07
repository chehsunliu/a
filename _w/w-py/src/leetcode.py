class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def f(i: int, local_ans: list[int]):
            if i >= len(nums):
                ans.append(local_ans[:])
                return

            local_ans.append(nums[i])
            f(i + 1, local_ans)
            local_ans.pop()
            f(i + 1, local_ans)

        f(0, [])
        return ans
