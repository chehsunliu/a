class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for c in s:
            if c.isdigit():
                if stack and isinstance(stack[-1], int):
                    stack[-1] = 10 * stack[-1] + int(c)
                else:
                    stack.append(int(c))
            elif c == "[":
                stack.append(c)
            elif c.isalpha():
                if stack:
                    if isinstance(stack[-1], str) and stack[-1] != "[":
                        stack[-1] += c
                    else:
                        stack.append(c)
                else:
                    stack.append(c)
            else:
                assert c == "]"

                s_tmp = ""
                while isinstance(stack[-1], str) and stack[-1] != "[":
                    s_tmp = stack.pop() + s_tmp

                stack.pop()
                count = stack.pop()
                stack.append(s_tmp * count)

        return "".join(stack)


# 3[a2[c]a2[c]]
# 3[accaa 2 c]
# 3[2[x]]
# 3[]