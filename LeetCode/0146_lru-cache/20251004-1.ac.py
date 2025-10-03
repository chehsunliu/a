class Node:
    def __init__(self, key: int | None = None, value: int = -1):
        self.prev = None
        self.next = None
        self.key = key
        self.value = value


class LRUCache:
    def __init__(self, capacity: int):
        self.head = Node()
        self.tail = Node()
        self.capacity = capacity
        self.storage = {}

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.storage:
            return -1

        node = self.storage[key]

        node.prev.next = node.next
        node.next.prev = node.prev

        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.storage:
            node = self.storage[key]
            node.value = value

            node.prev.next = node.next
            node.next.prev = node.prev

            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node

            return

        if len(self.storage) < self.capacity:
            node = Node(key=key, value=value)
            self.storage[key] = node

            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node

            return

        del self.storage[self.head.next.key]
        self.head.next = self.head.next.next
        self.head.next.prev = self.head

        node = Node(key=key, value=value)
        self.storage[key] = node

        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)