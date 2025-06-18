class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        @cache
        def f(i1: int, i2: int):
            if i1 < 0 or i2 < 0:
                return sum([ord(s1[i]) for i in range(i1 + 1)]) + sum([ord(s2[i]) for i in range(i2 + 1)])

            v1 = f(i1 - 1, i2) + ord(s1[i1])

            v2 = 0
            while i2 >= 0 and s1[i1] != s2[i2]:
                v2 += ord(s2[i2])
                i2 -= 1

            if i2 >= 0:
                v2 += f(i1 - 1, i2 - 1)
            else:
                v2 += f(i1, i2)

            return min(v1, v2)

        return f(len(s1) - 1, len(s2) - 1)


"""
delete
  ^^ ^
leet
^^^
"""