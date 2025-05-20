# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        root.parent = None
        visited = set()

        queue = deque()
        queue.append(root)
        visited.add(root.val)

        start_node = None

        while queue:
            node = queue.popleft()
            if node.val == target.val:
                start_node = node

            vs = [node.left, node.right]
            for v in vs:
                if v is None or v.val in visited:
                    continue
                v.parent = node
                visited.add(v.val)
                queue.append(v)

        assert start_node

        ds = {}

        queue.append(start_node)
        ds[start_node.val] = 0
        ans = []

        while queue:
            node = queue.popleft()
            d = ds[node.val]
            if d == k:
                ans.append(node.val)

            vs = [node.parent, node.left, node.right]
            for v in vs:
                if v is None or (v.val in ds and ds[v.val] <= d + 1):
                    continue

                ds[v.val] = d + 1
                queue.append(v)

        return ans
