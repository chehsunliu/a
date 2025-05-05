dp = {}

class Solution:
    def countBits(self, n: int) -> List[int]:
        def f(v: int):
            global dp
            if v in dp:
                return dp[v]

            count = 0
            v_original = v
            while v > 0:
                if v in dp:
                    count += dp[v]
                    break

                count += v % 2 == 1
                v //= 2

            dp[v_original] = count
            return count

        return [f(v) for v in range(n + 1)]