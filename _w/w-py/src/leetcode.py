class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []

        def f(i: int, local_ans: list[int], acc: int):
            if acc > target:
                return

            if acc == target:
                ans.append(local_ans[:])
                return

            if i >= len(candidates):
                return

            local_ans.append(candidates[i])
            f(i, local_ans, acc + candidates[i])
            local_ans.pop()
            f(i + 1, local_ans, acc)

        f(0, [], 0)
        return ans