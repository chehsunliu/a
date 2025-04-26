mod = 1000000007


class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        n = len(conversions) + 1
        ans = [0] * n

        map = {}
        for su, tu, factor in conversions:
            if su not in map:
                map[su] = []

            map[su].append((tu, factor))

        queue = deque()
        queue.append((0, 1))

        while len(queue) > 0:
            su, value = queue.popleft()
            ans[su] = value

            if su not in map:
                continue

            for tu, factor in map[su]:
                tu_value = (value * factor) % mod
                queue.append((tu, tu_value))

        return ans
