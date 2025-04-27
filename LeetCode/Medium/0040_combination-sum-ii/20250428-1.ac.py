class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        counts = [0] * 51
        for v in candidates:
            counts[v] += 1

        nums = sorted(set(candidates))
        ans = []

        def f(index: int, arr: list[int], acc: int):
            nonlocal ans

            if acc == target:
                ans.append(arr[:])
                return

            if acc > target:
                return

            if index >= len(nums):
                return

            arr += [nums[index]] * counts[nums[index]]
            acc += nums[index] * counts[nums[index]]

            for _ in range(counts[nums[index]]):
                f(index + 1, arr, acc)
                acc -= nums[index]
                arr.pop()

            f(index + 1, arr, acc)

        f(0, [], 0)
        return ans
