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
        
        my_map = {}
        cur = head
        while cur:
            my_map[cur] = Node(cur.val)
            cur = cur.next
        
        dummy = Node(0)
        new_cur = dummy
        cur = head

        while cur:
            new_cur.next = my_map[cur]
            new_cur.next.random = my_map[cur.random] if cur.random else None

            cur = cur.next
            new_cur = new_cur.next
        return dummy.next