class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = { ")": "(", "}": "{", "]": "[" }

        for c in s:
            if c in m:
                if len(stack) == 0:
                    return False
                if stack.pop() != m[c]:
                    return False
            else:
                stack.append(c)

        return len(stack) == 0