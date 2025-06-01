class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        words = set(wordList)

        queue = deque()
        queue.append(beginWord)

        visited = {}
        visited[beginWord] = 0

        while queue:
            u = queue.popleft()

            for i in range(len(u)):
                for j in range(26):
                    c = chr(ord('a') + j)
                    if c == u[i]:
                        continue

                    v = u[:i] + c + u[i + 1:]
                    if v not in words:
                        continue
                    if v in visited and visited[v] <= visited[u] + 1:
                        continue
                    visited[v] = visited[u] + 1
                    queue.append(v)

        return visited[endWord] + 1 if endWord in visited else 0