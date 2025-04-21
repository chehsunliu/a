class Solution:
    def numberOfArrays(self, differences: List[int], lower: int, upper: int) -> int:
        v = 0
        minimum, maximum = v, v

        for diff in differences:
            v += diff
            minimum = min(minimum, v)
            maximum = max(maximum, v)

        # minimum += lower - minimum
        if maximum + lower - minimum > upper:
            return 0

        maximum += lower - minimum
        return upper - maximum + 1

# ...
# 1 2 -1 3
# 2 3 0 4
# 3 4 1 5
# 4 5 2 6
# 5 6 3 7
# ...