class Solution:
    def compress(self, chars: List[str]) -> int:
        i = 0
        l, r = 0, 1
        while r < len(chars):
            if chars[l] == chars[r]:
                r += 1
                continue

            count = r - l
            s = chars[l] + str(count) if count > 1 else chars[l]
            chars[i:i + len(s)] = [c for c in s]
            i += len(s)
            l = r
            r += 1

        count = r - l
        s = chars[l] + str(count) if count > 1 else chars[l]
        chars[i:i + len(s)] = [c for c in s]
        i += len(s)
        return i