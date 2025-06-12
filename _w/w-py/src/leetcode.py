class Trie:
    def __init__(self):
        self.children: 'dict[str, Trie]' = {}
        self.is_word = False

    def add(self, word: str, i: int):
        if i == len(word):
            return
        if word[i] not in self.children:
            self.children[word[i]] = self.__class__()

        self.children[word[i]].add(word, i + 1)
        if i == len(word) - 1:
            self.children[word[i]].is_word = True

    def find(self, word: str, i: int, out: list[int]):
        if i == len(word):
            return
        if word[i] not in self.children:
            return

        if self.children[word[i]].is_word:
            out.append(i + 1)
        return self.children[word[i]].find(word, i + 1, out)

    def __repr__(self):
        return str(self.children) + f"({self.is_word})"


class Solution:
    def addBoldTag(self, s: str, words: List[str]) -> str:
        trie = Trie()
        for word in words:
            trie.add(word, 0)

        intervals = []
        for i in range(len(s)):
            out = []
            trie.find(s, i, out)
            if len(out) > 0:
                intervals.append((i, out[-1]))

        # print(intervals)

        intervals2 = []
        for i1, i2 in intervals:
            if len(intervals2) == 0:
                intervals2.append((i1, i2))
                continue

            j1, j2 = intervals2[-1]
            if j2 >= i1:
                intervals2.pop()
                intervals2.append((min(i1, j1), max(i2, j2)))
            else:
                intervals2.append((i1, i2))

        if len(intervals2) == 0:
            return s

        ans = ""
        prev = 0, 0
        for a, b in intervals2:
            ans += s[prev[1]:a] + f"<b>{s[a:b]}</b>"
            prev = a, b
        ans += s[prev[1]:]

        return ans


# abcde
# a
# ab
# abc
# abcd