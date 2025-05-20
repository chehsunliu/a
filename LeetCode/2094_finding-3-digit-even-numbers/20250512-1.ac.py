class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
        ans = set()

        def f2(v: int):
            nonlocal ans

            if v >= 100 and v % 2 == 0:
                ans.add(v)

        def f(index: int, arr: list[int]):
            if len(arr) == 3:
                f2(arr[0] * 100 + arr[1] * 10 + arr[2])
                f2(arr[0] * 100 + arr[2] * 10 + arr[1])
                f2(arr[1] * 100 + arr[0] * 10 + arr[2])
                f2(arr[1] * 100 + arr[2] * 10 + arr[0])
                f2(arr[2] * 100 + arr[0] * 10 + arr[1])
                f2(arr[2] * 100 + arr[1] * 10 + arr[0])
                return

            if index >= len(digits):
                return

            arr.append(digits[index])
            f(index + 1, arr)
            arr.pop()
            f(index + 1, arr)

        f(0, [])
        return sorted(ans)