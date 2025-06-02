class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        row_count = len(words)
        col_count = 0
        for s in words:
            col_count = max(col_count, len(s))

        k_count = max(row_count, col_count)

        for i in range(row_count):
            if len(words[i]) < k_count:
                words[i] = words[i] + " " * (k_count - len(words[i]))

        for _ in range(k_count - row_count):
            words.append(" " * k_count)

        ans = True
        for k in range(k_count):
            for v in range(k_count):
                ans = ans and (words[k][v] == words[v][k])

        return ans