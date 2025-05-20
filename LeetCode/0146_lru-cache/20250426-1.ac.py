class Node:
    def __init__(self, kv: (int, int), prev=None, next=None):
        self.key = kv[0]
        self.value = kv[1]
        self.prev = prev
        self.next = next


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head = Node((0, 0)) # point to the most recently used k/v.
        self.tail = Node((0, 0))

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1

        # h - 1 - 2 - 3 - 4 - 5 | k = 3
        # h - 3 - 1 - 2 - 4 - 5
        node = self.map[key]
        node_l = node.prev
        node_r = node.next
        node_l.next = node_r
        node_r.prev = node_l

        head_next = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = head_next
        head_next.prev = node

        return node.value

    def put(self, key: int, value: int) -> None:
        if key not in self.map:
            if len(self.map) == self.capacity:
                node = self.tail.prev
                node_l = node.prev
                node_l.next = self.tail
                self.tail.prev = node_l
                del self.map[node.key]

            node = Node((key, value))
        else:
            node = self.map[key]
            node.value = value

            node_l = node.prev
            node_r = node.next
            node_l.next = node_r
            node_r.prev = node_l

        head_next = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = head_next
        head_next.prev = node
        self.map[key] = node


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)