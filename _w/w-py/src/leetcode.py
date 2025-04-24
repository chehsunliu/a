class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)

        while l <= r:
            w0 = (l + r) // 2
            d0 = f(weights, w0)

            if d0 <= days:
                r = w0 - 1
            else:
                l = w0 + 1

        return l


def f(weights: list[int], w: int) -> int:
    days = 0
    acc = 0
    for weight in weights:
        if acc + weight > w:
            days += 1
            acc = weight
        else:
            acc += weight
    return days + 1