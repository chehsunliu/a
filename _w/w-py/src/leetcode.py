# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        ptr1 = ptr2 = dummy
        ptr1_prev = None

        while True:
            if not ptr2:
                break
            ptr2 = ptr2.next

            ptr1_prev = ptr1
            ptr1 = ptr1.next

            if not ptr2:
                break
            ptr2 = ptr2.next

        ptr1_prev.next = ptr1.next

        return dummy.next