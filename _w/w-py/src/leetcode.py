class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        ans = []

        def f(z: str, ip: list[str]):
            if len(z) == 0:
                if len(ip) == 4:
                    ans.append(".".join(ip))
                    return
                return

            if len(ip) >= 4:
                return

            for i in range(1, len(z) + 1):
                token: str = z[:i]
                v = int(token)
                if v > 255:
                    return
                if v != 0 and token[0] == "0":
                    return
                if v == 0 and len(token) > 1:
                    return

                ip.append(token)
                f(z[i:], ip)
                ip.pop()

        f(s, [])
        return ans
