class Solution:
    def countAndSay(self, n: int) -> str:
        if n == 1:
            return "1"

        ans = ""
        s = self.countAndSay(n - 1)
        current_c = s[0]
        count = 0

        for c in s:
            if c == current_c:
                count += 1
            else:
                ans += str(count) + current_c
                count = 1
                current_c = c

        ans += str(count) + current_c
        return ans
