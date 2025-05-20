# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        children = {}
        parents = {}

        for a in range(n):
            children[a] = []
            parents[a] = []

        for a in range(n):
            for b in range(a + 1, n):
                if knows(a, b):
                    children[a].append(b)
                    parents[b].append(a)
                if knows(b, a):
                    parents[a].append(b)
                    children[b].append(a)

        for k, v in parents.items():
            if len(v) < n - 1:
                continue

            if len(children[k]) > 0:
                continue

            return k
        return -1