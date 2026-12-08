class ListNode:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = ListNode(0, 0)
        self.tail = ListNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        node = self.insert(node)
        return node.val

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node
        return node

    def insert(self, node):
        head_next = self.head.next
        self.head.next = node
        head_next.prev = node
        node.prev = self.head
        node.next = head_next
        return node
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)


            self.insert(node)
            node.val = value

        else:
            if len(self.cache) == self.capacity:
                node = self.tail.prev
                self.remove(node)
                del self.cache[node.key]

            new_node = ListNode(key, value)
            self.insert(new_node)
            self.cache[key] = new_node
        

