class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates)
        ans = []

        def f(index: int, arr: list[int], acc: int):
            nonlocal ans

            if acc == target:
                ans.append(arr[:])
                return

            if acc > target:
                return

            if index >= len(candidates):
                return

            arr.append(candidates[index])
            f(index, arr, acc + candidates[index])
            arr.pop()
            f(index + 1, arr, acc)

        f(0, [], 0)
        return ans