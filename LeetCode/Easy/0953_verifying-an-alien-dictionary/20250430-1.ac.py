class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        alphas = "abcdefghijklmnopqrstuvwxyz"
        m = {a: b for a, b in zip(order, alphas)}

        def f(s: str) -> str:
            return "".join([m[c] for c in s])

        words2 = sorted(words, key=lambda s: f(s))
        return words == words2
