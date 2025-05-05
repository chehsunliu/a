class Solution:
    def numTilings(self, n: int) -> int:
        dp_f, dp_p = {}, {}

        def f(k: int) -> int:
            assert k > 0
            if k <= 2:
                return k

            if k in dp_f:
                return dp_f[k]

            result = f(k - 1) + f(k - 2) + 2 * p(k - 1)
            dp_f[k] = result
            return result

        def p(k: int) -> int:
            assert k > 1
            if k == 2:
                return 1

            if k in dp_p:
                return dp_p[k]

            result = p(k - 1) + f(k - 2)
            dp_p[k] = result
            return result

        return f(n) % 1_000_000_007


"""
f(1)
A
A

f(2)
AB
AB
-
AA
BB

f(k) = f(k - 1) + f(k - 2) + p(k - 1) * 2
p(k) = p(k - 1) + f(k - 2)

"""
