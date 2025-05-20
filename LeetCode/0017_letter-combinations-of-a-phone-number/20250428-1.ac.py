class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        digit_to_alphas = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        ans = []

        def f(index: int, s: str):
            nonlocal digit_to_alphas, ans

            if index >= len(digits):
                ans.append(s)
                return

            for c in digit_to_alphas[digits[index]]:
                s += c
                f(index + 1, s)
                s = s[:-1]

        f(0, "")
        return ans