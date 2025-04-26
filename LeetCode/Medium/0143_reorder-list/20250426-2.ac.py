# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        head2 = split_second_half(head)
        head2 = reverse(head2)

        # 1 2 3
        # 6 5 4
        while head2:
            head_next = head.next
            head2_next = head2.next

            head.next = head2
            head2.next = head_next

            head = head_next
            head2 = head2_next

def split_second_half(head: ListNode | None) -> ListNode:
    """
    1 2
    ^
    1 2 3
      ^ ^
    1 2 3 4
      ^ ^
    1 2 3 4 5
        ^   ^
    1 2 3 4 5 6
        ^   ^
    1 2 3 4 5 6 7
          ^     ^
    """

    ptr_1x = ptr_2x = head

    while ptr_2x.next and ptr_2x.next.next:
        ptr_2x = ptr_2x.next.next
        ptr_1x = ptr_1x.next

    result = ptr_1x.next
    ptr_1x.next = None
    return result


def reverse(head: ListNode | None) -> ListNode:
    ptr = head
    ptr_prev = None

    while ptr:
        ptr_next = ptr.next
        ptr.next = ptr_prev
        ptr_prev = ptr

        ptr = ptr_next

    return ptr_prev