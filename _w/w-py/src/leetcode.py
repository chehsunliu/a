class Solution:
    def removeStars(self, s: str) -> str:
        stack = []
        for c in s:
            if len(stack) == 0 or c != "*":
                stack.append(c)
                continue

            stack.pop()
        return "".join(stack)
