class Solution:
    def minDominoRotations(self, tops: List[int], bottoms: List[int]) -> int:
        count = f2(tops, bottoms)
        v1 = f(tops, bottoms)
        v2 = f(bottoms, tops)
        if v1 is None and v2 is None:
            return -1

        if v1 is not None:
            return min(v1, len(tops) - v1 - count)

        if v2 is not None:
            return min(v2, len(tops) - v2 - count)

        return min([v1, v2, len(tops) - v1 - count, len(tops) - v2 - count])


def f(tops: list[int], bottoms: list[int]) -> int | None:
    rotations = 0
    for i in range(1, len(tops)):
        if tops[i] == tops[0]:
            continue

        if bottoms[i] != tops[0]:
            return None

        rotations += 1
    return rotations


def f2(tops: list[int], bottoms: list[int]) -> int:
    return sum([1 for v1, v2 in zip(tops, bottoms) if v1 == v2])
