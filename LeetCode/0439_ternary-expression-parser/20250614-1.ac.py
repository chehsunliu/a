class Solution:
    def parseTernary(self, expression: str) -> str:
        stack = []
        i = 0
        expr2 = None

        while i < len(expression):
            if len(stack) == 0:
                assert expression[i + 1] == "?"
                stack.append([expression[i] == "T"])
                i += 2
                continue

            if len(stack[-1]) == 1:
                if expression[i + 1] == "?":
                    stack.append([expression[i] == "T"])
                else:
                    stack[-1].append(expression[i])
                i += 2
                continue

            if i + 1 < len(expression) and expression[i + 1] == "?":
                stack.append([expression[i] == "T"])
                i += 2
                continue

            expr2 = expression[i]
            while len(stack) > 0 and len(stack[-1]) == 2:
                cond, expr1 = stack.pop()
                expr2 = expr1 if cond else expr2
            if len(stack) > 0:
                stack[-1].append(expr2)
            i += 2

        return expr2
