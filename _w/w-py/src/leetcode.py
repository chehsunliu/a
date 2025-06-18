class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        sum1 = [0 for _ in range(len(s1))]
        sum2 = [0 for _ in range(len(s2))]

        for i in range(len(s1)):
            if i == 0:
                sum1[i] = ord(s1[i])
            else:
                sum1[i] = sum1[i - 1] + ord(s1[i])

        for i in range(len(s2)):
            if i == 0:
                sum2[i] = ord(s2[i])
            else:
                sum2[i] = sum2[i - 1] + ord(s2[i])

        @cache
        def f(i1: int, i2: int):
            if i1 < 0 or i2 < 0:
                return (sum1[i1] if i1 >= 0 else 0) + (sum2[i2] if i2 >= 0 else 0)

            v1 = f(i1 - 1, i2) + ord(s1[i1])

            if s1[i1] == s2[i2]:
                v2 = f(i1 - 1, i2 - 1)
            else:
                v2 = f(i1, i2 - 1) + ord(s2[i2])

            return min(v1, v2)

        return f(len(s1) - 1, len(s2) - 1)


"""
delete
  ^^ ^
leet
^^^
"""