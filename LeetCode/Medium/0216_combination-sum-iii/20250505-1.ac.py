class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        ans = []

        def f(v: int, acc: int, arr: list[int]):
            nonlocal ans

            if acc == n:
                if len(arr) == k:
                    ans.append(arr[:])
                return

            if v >= 10:
                return

            if len(arr) >= k:
                return

            arr.append(v)
            f(v + 1, acc + v, arr)
            arr.pop()
            f(v + 1, acc, arr)

        f(1, 0, [])
        return ans