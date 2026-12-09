class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        self.freq = 1

class DoublyLinkedList:
    def __init__(self):
        self.head = ListNode(0, 0)
        self.tail = ListNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node
        return node

    def insert(self, node):
        head_next = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = head_next
        head_next.prev = node
        return node

class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.freq_list = {}
        self.min_freq = 0
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        freq = node.freq
        self.freq_list[freq].remove(node)

        old_list = self.freq_list[freq]
        if old_list.head.next == old_list.tail:
            del self.freq_list[freq]
            if self.min_freq == freq:
                self.min_freq += 1
        node.freq += 1
        if freq + 1 not in self.freq_list:
            self.freq_list[freq + 1] = DoublyLinkedList()
        self.freq_list[freq + 1].insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.get(key)
            node = self.cache[key]
            node.val = value
        
        else:
            if self.capacity == len(self.cache):
                need_to_remove = self.freq_list[self.min_freq].tail.prev
                self.freq_list[need_to_remove.freq].remove(need_to_remove)
                the_list = self.freq_list[need_to_remove.freq]
                if the_list.head.next == the_list.tail:
                    del self.freq_list[need_to_remove.freq]
                # i m not sure about the min_ferq in here
                del self.cache[need_to_remove.key]
            # insert
            new_node = ListNode(key, value)
            if 1 not in self.freq_list:
                self.freq_list[1] = DoublyLinkedList()
            self.freq_list[1].insert(new_node)
            self.cache[key] = new_node 
            self.min_freq = 1


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)