# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        celebrity_candidate = 0

        for b in range(1, n):
            if not knows(celebrity_candidate, b):
                continue

            celebrity_candidate = b

        for a in range(n):
            if a == celebrity_candidate:
                continue

            if knows(celebrity_candidate, a):
                return -1

            if not knows(a, celebrity_candidate):
                return -1

        return celebrity_candidate
