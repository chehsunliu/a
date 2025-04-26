# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        ptr_l = head
        ptr_l_prev = dummy

        for _ in range(left - 1):
            ptr_l_prev = ptr_l
            ptr_l = ptr_l.next

        ptr = ptr_l
        ptr_prev = None

        for _ in range(right - left + 1):
            ptr_next = ptr.next
            ptr.next = ptr_prev
            ptr_prev = ptr
            ptr = ptr_next

        ptr_l.next = ptr
        ptr_l_prev.next = ptr_prev

        return dummy.next

# 1 ptr_l_prev
# 2 ptr_l
# 3
# 4 ptr_prev
# 5 ptr