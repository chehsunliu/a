def add(a: int, b: int) -> int:
    return a + b


def sub(a: int, b: int) -> int:
    return a - b


def mul(a: int, b: int) -> int:
    return a * b


def div(a: int, b: int) -> int:
    is_negative = a * b < 0
    return (-1 if is_negative else 1) * (abs(a) // abs(b))


ops = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div
}


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c not in ops:
                stack.append(int(c))
                continue

            op = ops[c]
            v2 = stack.pop()
            v1 = stack.pop()
            v = op(v1, v2)
            stack.append(v)

        assert len(stack) == 1
        return stack[0]