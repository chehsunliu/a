class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        is_negative = (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0)
        dividend, divisor = abs(dividend), abs(divisor)

        divisors = []

        dv = divisor
        c = 1
        while dv <= dividend:
            divisors.append((dv, c))
            dv = dv + dv
            c = c + c

        ans = 0
        i = len(divisors) - 1
        while i >= 0:
            dv, c = divisors[i]
            if dividend >= dv:
                dividend -= dv
                ans += c
            else:
                i -= 1

        ans = -ans if is_negative else ans

        if ans == 2147483648:
            return ans - 1

        return ans
