class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def f(ss: str):
            d = {}
            for c in ss:
                d[c] = d.get(c, 0) + 1
            return d

        freq1 = f(s)
        freq2 = f(t)

        if len(freq1) != len(freq2):
            return False

        for k, v in freq1.items():
            if k not in freq2:
                return False

            if freq2[k] != v:
                return False

        return True