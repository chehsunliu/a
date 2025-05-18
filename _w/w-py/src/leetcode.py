class Solution:
    def areSentencesSimilar(self, sentence1: List[str], sentence2: List[str], similarPairs: List[List[str]]) -> bool:
        if len(sentence1) != len(sentence2):
            return False

        m = {}
        for x, y in similarPairs:
            if x not in m:
                m[x] = set()
            if y not in m:
                m[y] = set()
            m[x].add(y)
            m[y].add(x)

        for i in range(len(sentence1)):
            w1, w2 = sentence1[i], sentence2[i]
            if w1 == w2:
                continue

            if w1 in m and w2 in m[w1]:
                continue

            return False

        return True