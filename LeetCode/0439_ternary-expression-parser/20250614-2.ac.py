class Solution:
    def parseTernary(self, expression: str) -> str:
        tokens = [c for c in expression]
        stack = []

        while True:
            expr1 = tokens.pop()
            symbol = tokens.pop()
            if symbol == ":":
                stack.append(expr1)
                continue

            cond = tokens.pop()
            expr2 = stack.pop()
            v = expr1 if cond == "T" else expr2
            if len(tokens) == 0:
                return v

            if tokens[-1] == "?":
                tokens.append(v)
            else:
                stack.append(v)
                tokens.pop()
