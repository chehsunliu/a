class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []

        def f(v: int, arr: list[int]):
            nonlocal ans

            if len(arr) == k:
                ans.append(arr[:])
                return

            if v > n:
                return

            arr.append(v)
            f(v + 1, arr)
            arr.pop()
            f(v + 1, arr)

        f(1, [])
        return ans