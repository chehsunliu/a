class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        l, r = 0, 1
        ans = [c for c in dominoes]

        while l < len(dominoes) and r < len(dominoes):
            if dominoes[r] == ".":
                r += 1
                continue

            if dominoes[l] == dominoes[r] or (dominoes[l] == "." and dominoes[r] == "L"):
                ans[l:r] = [dominoes[r]] * (r - l)

            elif dominoes[l] == "R" and dominoes[r] == "L":
                i, j = l + 1, r - 1
                while i < j:
                    ans[i], ans[j] = dominoes[l], dominoes[r]
                    i += 1
                    j -= 1

            else:
                pass

            l = r
            r += 1

        if dominoes[l] == "R":
            ans[l:] = ["R"] * (len(dominoes) - l)

        return "".join(ans)