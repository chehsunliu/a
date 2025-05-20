class Solution:
    def maxTaskAssign(self, tasks: List[int], workers: List[int], pills: int, strength: int) -> int:
        tasks = sorted(tasks, reverse=True)
        workers = sorted(workers, reverse=True)

        completed_by = [None for _ in tasks]
        w = 0
        for t in range(len(tasks)):
            if w >= len(workers):
                break

            if workers[w] < tasks[t]:
                continue

            completed_by[t] = w
            w += 1

        if w >= len(workers):
            return len(workers)

        for t in range(len(tasks)):
            if w >= len(workers):
                break

            if pills == 0:
                return sum([1 for w in completed_by if w is not None])

            if completed_by[t] is not None:
                continue

            if workers[w] + strength < tasks[t]:
                continue

            completed_by[t] = w
            pills -= 1
            w += 1

        if w >= len(workers):
            return len(workers)

        return 0


# t: 9 9 8 5 5
# p: 5 x 1
# w:       6 6 4 2 1

# t: 9 9 8 5 5 3
# p: 5 x 2
# w:       6 6 4 4 1

# p: 4 x 2
# t: 9 9 8 5 5
# w:       6 6 4 4 0
# w:     4 6 6   4 0

# t: 9 9 8
# p: 6 x 2
# w: 9 9 3

# p: 8 x 2
# t: 12 9 9 8 7 5 4 3
# w:    9 9     5   3 2
# w:    9 9 2   5   3
# w:    2 9     5   3

# p: 8 x 2
# t: 12 9 9 8 7 5 4 3
# w:    9 9     5   3 2 2
# w:    9 9 2 2 5   3

# w:    9 9     5   3 2 2
# w:    2 9     5   3   2 | 9
# w:    2 2     5   3     | 9 9

# p: 7 * 2
# t: 12 9 9 5 3
# w:    9 9 5 3 2 2
# w:  9 2 9 5 3   2
# w:    2 2 5 3     | 9 9

# t: 9 9 8 5 5
# p: 5 x 2
# w:       6 6 1

# t: 9 8 7 6 5 4
# p: 1 x 5
# w:     7 6 5 4 3

# 2 x 2
# 8 6 5 4 4 3
#   6   4 4 3 | 2 2 1
#     ^ ^
#   6   2 4 3 | 4 2 1
#     ^   ^
#   6 4 2 4 3 | 2 1
#   ^     ^
#   6 4 2 2 3 | 4 1
#   ^       ^
#   4 4 2 2 3 | 6 1
# ^         ^
# 6 4 4 2 2 3 | 1
# ^         ^
