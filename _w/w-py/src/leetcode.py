class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def div(a: int, b: int) -> int:
            if a < 0 and b > 0:
                return - ((-a) // b)
            if a > 0 and b < 0:
                return - (a // (-b))
            if a < 0 and b < 0:
                return (-a) // (-b)
            return a // b

        operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": div,
        }

        nums = []
        for token in tokens:
            if token in operations:
                op = operations[token]
                v2 = nums.pop()
                v1 = nums.pop()
                nums.append(op(v1, v2))
            else:
                nums.append(int(token))
        return nums[0]