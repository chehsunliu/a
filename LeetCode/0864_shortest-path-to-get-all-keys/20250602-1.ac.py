offsets = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]

class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        gs = [[c for c in line] for line in grid]
        s = search_start(gs)
        desire_state = get_desire_state(gs)

        state = (False,) * 6
        ds = {}
        ds[state] = [[None for _ in range(len(gs[0]))] for _ in range(len(gs))]
        ds[state][s[0]][s[1]] = 0

        queue = deque()
        queue.append((state, s))

        ans = None
        while queue:
            state, u = queue.popleft()
            if state == desire_state:
                if ans is None:
                    ans = ds[desire_state][u[0]][u[1]]
                else:
                    ans = min(ans, ds[desire_state][u[0]][u[1]])

            for offset in offsets:
                v = u[0] + offset[0], u[1] + offset[1]
                if v[0] < 0 or v[1] < 0 or v[0] >= len(gs) or v[1] >= len(gs[0]):
                    continue
                c = gs[v[0]][v[1]]
                if c == "#":
                    continue
                if c in "ABCDEF" and not state[ord(c) - ord("A")]:
                    continue
                if ds[state][v[0]][v[1]] is not None and ds[state][v[0]][v[1]] <= ds[state][u[0]][u[1]] + 1:
                    continue
                ds[state][v[0]][v[1]] = ds[state][u[0]][u[1]] + 1
                if c in "abcdef":
                    k = ord(c) - ord("a")
                    new_state = state[:k] + (True,) + state[k + 1:]
                    if new_state not in ds:
                        ds[new_state] = [[None for _ in range(len(gs[0]))] for _ in range(len(gs))]
                    ds[new_state][v[0]][v[1]] = ds[state][v[0]][v[1]]
                    queue.append((new_state, v))
                else:
                    queue.append((state, v))

        return ans if ans is not None else -1


def search_start(gs: list[list[str]]) -> tuple[int, int]:
    for i in range(len(gs)):
        for j in range(len(gs[0])):
            if gs[i][j] == "@":
                return i, j

    assert False


def get_desire_state(gs: list[list[str]]) -> tuple:
    count = 0
    for i in range(len(gs)):
        for j in range(len(gs[0])):
            if gs[i][j] in "abcdef":
                count += 1
    return (True,) * count + (False,) * (6 - count)