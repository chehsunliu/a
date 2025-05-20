class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        l, r = 0, len(people) - 1

        count = 0
        while l - r < 1:
            if people[l] + people[r] > limit:
                r -= 1
            else:
                l += 1
                r -= 1
            count += 1

        return count


# 1 2 2 3
# 3 3 4 4, 7
# (3, 3) (4) (4)
# (3, 4) (3, 4)