class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        vs = set()

        for i in range(len(s)):
            for j in range(i + 1, len(s) + 1):
                vs.add(int(s[i:j]))

        if 0 in vs:
            vs.remove(0)
        if 1 in vs:
            vs.remove(1)

        vs = sorted(list(vs))
        primes = [v for v in vs if is_prime(v)]
        return sum(primes[-3:])


def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True

# 5
# 51
# 513
# 13
# 3