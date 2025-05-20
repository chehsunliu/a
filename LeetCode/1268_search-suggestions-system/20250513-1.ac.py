class Node:
    def __init__(self):
        self.children = [None for _ in range(26)]
        self.has_children = False
        self.is_word = False


class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        root = Node()

        for product in products:
            node = root
            for c in product:
                index = ord(c) - ord('a')
                if node.children[index] is None:
                    node.children[index] = Node()
                node.has_children = True
                node = node.children[index]
            node.is_word = True

        def f(node: Node, result: list[str], results: list[str]):
            if len(results) >= 3:
                return

            if not node.has_children:
                results.append("".join(result))
                return

            if node.is_word:
                results.append("".join(result))

            has_children = False
            for i, next_node in enumerate(node.children):
                if next_node is None:
                    continue
                has_children = True
                result.append(chr(i + 97))
                f(next_node, result, results)
                result.pop()

        node = root
        ans = []
        prefix = []
        for i, c in enumerate(searchWord):
            index = ord(c) - ord('a')
            if node.children[index] is None:
                ans += [[]] * (len(searchWord) - i)
                break

            prefix.append(c)
            results = []
            f(node.children[index], prefix, results)
            ans.append(results)
            node = node.children[index]

        return ans

# mobile
# moneypot
# monitor
# mouse
# mousepad