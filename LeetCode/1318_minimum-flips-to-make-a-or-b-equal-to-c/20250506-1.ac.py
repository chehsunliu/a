class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        count = 0

        while a > 0 or b > 0 or c > 0:
            bit_a = a % 2
            bit_b = b % 2
            bit_c = c % 2

            a //= 2
            b //= 2
            c //= 2

            if bit_a | bit_b == bit_c:
                continue

            if bit_c == 1:
                count += bit_a == 0 or bit_b == 0
            else:
                count += bit_a == 1
                count += bit_b == 1

        return count