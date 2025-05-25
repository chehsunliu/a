class Solution:
    def resultingString(self, s: str) -> str:
        if len(s) < 2:
            return s

        stack = []
        for c in s:
            if len(stack) == 0:
                stack.append(c)
                continue

            if f(stack[-1], c):
                stack.pop()
                continue

            stack.append(c)

        return "".join(stack)


def f(c1: str, c2: str) -> bool:
    if abs(ord(c1) - ord(c2)) == 1:
        return True

    if (c1 == "a" and c2 == "z") or (c1 == "z" and c2 == "a"):
        return True

    return False