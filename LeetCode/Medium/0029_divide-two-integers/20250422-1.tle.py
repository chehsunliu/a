class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        is_negative = (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0)
        dividend, divisor = abs(dividend), abs(divisor)

        ans = 0
        while dividend >= divisor:
            dividend -= divisor
            ans += 1

        return -ans if is_negative else ans
