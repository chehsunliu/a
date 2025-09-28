class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)

        stack = []
        for i, t in enumerate(temperatures):
            while stack:
                i0, t0 = stack[-1]
                if t0 >= t:
                    break

                ans[i0] = i - i0
                stack.pop()

            stack.append((i, t))

        return ans