# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        _, head = f(head, n)
        return head

def f(node: ListNode | None, n: int):
    if not node:
        return 1, None

    i, node_next = f(node.next, n)
    node.next = node_next
    return i + 1, node.next if i == n else node