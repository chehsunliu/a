import sys
from collections import deque


if __name__ == "__main__":
    sys.stdin.readline()

    mp = []
    for line in sys.stdin:
        mp.append([c for c in line.rstrip()])

    groups = 0
    visited = [[False for _ in range(len(mp[0]))] for _ in range(len(mp))]

    for i in range(len(mp)):
        for j in range(len(mp[0])):
            if visited[i][j] or mp[i][j] == "#":
                continue

            queue = deque()
            queue.append((i, j))

            while queue:
                r, c = queue.popleft()
                if r < 0 or c < 0 or r >= len(mp) or c >= len(mp[0]):
                    continue
                if visited[r][c] or mp[r][c] == "#":
                    continue

                visited[r][c] = True
                queue.append((r + 1, c))
                queue.append((r, c + 1))
                queue.append((r - 1, c))
                queue.append((r, c - 1))

            groups += 1

    print(groups)
