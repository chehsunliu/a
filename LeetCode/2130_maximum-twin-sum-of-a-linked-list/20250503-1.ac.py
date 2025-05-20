# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        ans = 0

        def f(node: ListNode | None):
            nonlocal ans

            if node is None:
                return head

            pair_node = f(node.next)
            ans = max(ans, pair_node.val + node.val)
            return pair_node.next

        f(head)
        return ans