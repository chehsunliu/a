class Solution:
    def maxSubstrings(self, word: str) -> int:
        m = {}
        ps = [None for _ in range(len(word))]
        for i, c in enumerate(word):
            if c not in m:
                m[c] = deque()
                m[c].append(i)
                continue

            if len(m[c]) > 0:
                while m[c] and i - m[c][0] + 1 >= 4:
                    ps[m[c].popleft()] = i
                m[c].append(i)
            else:
                assert False

        count = 0
        prev_i = None
        # print(m)
        # print(ps)
        for i in range(len(ps)):
            if prev_i is None:
                if ps[i] is not None:
                    prev_i = i
            else:
                if ps[prev_i] == i:
                    count += 1
                    prev_i = None
                else:
                    if ps[i] is not None and ps[i] < ps[prev_i]:
                        prev_i = i
        return count


# 0123456
# acbccca
# 64xxxxx

# 0123456789
# abcdeafdef
# 5xx78x9xxx

# 0123456
# aaaeaaa
# 456xxxx

# 0123456789
# abeaebddae
# 3598