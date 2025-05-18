# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        children = {}
        parents = {}

        for a in range(n):
            children[a] = 0
            parents[a] = 0

        celebrity_candidates = {0}

        for b in range(1, n):
            if knows(0, b):
                celebrity_candidates.add(b)

        for a in range(n):
            for b in list(celebrity_candidates):
                if a == b:
                    continue

                if not knows(a, b):
                    celebrity_candidates.remove(b)

        for a in celebrity_candidates:
            count = sum([knows(a, b) for b in range(n) if a != b])
            if count == 0:
                return a

        return -1
