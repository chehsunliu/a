class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = set()
        f("", 0, 0, n, ans)
        return list(ans)


def f(s: str, l_count: int, r_count: int, n: int, ans: set()):
    if l_count == n and r_count == n:
        ans.add(s)
        return

    if l_count == n:
        ans.add(s + ")" * (n - r_count))
        return

    f(s + "(", l_count + 1, r_count, n, ans)

    if l_count >= r_count + 1:
        f(s + ")", l_count, r_count + 1, n, ans)
