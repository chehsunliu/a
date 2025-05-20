class Solution:
    def confusingNumber(self, n: int) -> bool:
        mp = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}
        tmp = n
        n2 = 0
        while tmp > 0:
            v = tmp % 10
            tmp //= 10

            if v not in mp:
                return False

            n2 = n2 * 10 + mp[v]
        return n2 != n
