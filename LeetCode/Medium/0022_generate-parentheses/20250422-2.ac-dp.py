class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        return list(f(n))


dp = {}


def f(n: int):
    if n == 1:
        return {"()"}

    if n in dp:
        return dp[n]

    result = set()

    for r in f(n - 1):
        result.add(f"({r})")

    for i in range(1, n):
        for r1 in f(i):
            for r2 in f(n - i):
                result.add(f"{r1}{r2}")

    dp[n] = result
    return result


# f(4)
# ( f(3) )
# f(3) f(1)
# f(2) f(2)
# f(1) f(3)

# f(3)
# | ( f(2) )
# | f(1) f(2)
# | f(2) f(1)

# f(2)
# | (f(1))
# | f(1) f(1)

# f(1)
# ()
