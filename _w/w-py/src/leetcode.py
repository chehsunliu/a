class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        f1 = ()

        f2 = () f1  = ()()
           = ( f1 ) = (())

        f3 = () f2  = ()()() ()(())
           = f2 ()  = ()()() (())()
           = ( f2 ) = (()()) ((()))
        """

        dp: dict[int, set[str]] = {}
        dp[1] = {"()"}

        def f(n: int) -> set[str]:
            if n in dp:
                return dp[n]

            out = set()

            for k in range(1, n):
                ss1 = f(k)
                ss2 = f(n - k)

                for s1 in ss1:
                    for s2 in ss2:
                        out.add(s1 + s2)

            for s in f(n - 1):
                out.add(f"({s})")

            dp[n] = out
            return out

        return list(f(n))
