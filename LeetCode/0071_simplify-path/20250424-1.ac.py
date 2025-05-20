class Solution:
    def simplifyPath(self, path: str) -> str:
        tokens = [p for p in path.split("/") if p != "" and p != "."]
        stack = []
        for token in tokens:
            if token == "..":
                if len(stack) > 0:
                    stack.pop()
            else:
                stack.append(token)

        return "/" + "/".join(stack)