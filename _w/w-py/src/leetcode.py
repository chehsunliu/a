"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mem = {}

        ptr = head
        ptr_prev = None

        while ptr:
            mem[id(ptr)] = Node(ptr.val)

            if ptr_prev:
                mem[id(ptr_prev)].next = mem[id(ptr)]

            ptr_prev = ptr
            ptr = ptr.next

        ptr = head
        while ptr:
            if ptr.random:
                mem[id(ptr)].random = mem[id(ptr.random)]
            ptr = ptr.next

        return mem[id(head)] if head else None