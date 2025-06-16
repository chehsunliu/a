# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteNodes(self, head: Optional[ListNode], m: int, n: int) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        ptr = dummy
        done = False

        while True:
            for _ in range(m):
                if ptr is None:
                    return head
                ptr = ptr.next

            if ptr is None:
                return head

            ptr2 = ptr.next
            ptr.next = None
            for _ in range(n):
                if ptr2 is None:
                    return head
                ptr2 = ptr2.next

            ptr.next = ptr2

        return head