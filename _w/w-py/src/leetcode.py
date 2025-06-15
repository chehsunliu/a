class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        z = {}
        for i, v in enumerate(nums):
            if v not in z:
                z[v] = []
            z[v].append(i)

        count = 0
        for vj in set(nums):
            if vj == 0:
                continue

            vik = vj * 2
            if vik not in z:
                continue

            js = z[vj] # 2 4
            iks = z[vik] # 1 3 5

            for j in js:
                c1 = bisect.bisect_right(iks, j)
                c2 = len(iks) - c1
                count += c1 * c2

        if 0 in z and len(z[0]) >= 3:
            js = z[0]
            for i, _ in enumerate(js):
                count += i * (len(js) - 1 - i)

        return count % 1_000_000_007


# 0 1 2
# 0 0 0 0 0