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

        # create and interleave copied nodes
        cur = head
        while cur:

            # create a new node with the same value
            new_node = Node(cur.val)

            # save the next original node before changing links
            next_node = cur.next

            # insert the copied node immediately after its original
            cur.next = new_node

            # connect the copied node to the next original node
            new_node.next = next_node

            cur = next_node

        # The list now looks like:
        # A -> A' -> B -> B' -> C -> C'
        
        # connect random pointers now
        cur = head
        while cur:

            # cur is always an original node
            # cur.next is its corresponding copied node
            if cur.random:

                # cur.random points to an original node
                # cur.random.next points to its copy
                cur.next.random = cur.random.next

            # move two steps to skip the copy and
            # reach the next original node
            cur = cur.next.next

        # all copied nodes now have correct random pointers
        # the original and copied nodes are still interleaved

        # seperate the two linked lists
        dummy = Node(0)
        new_cur = dummy
        cur = head

        while cur and cur.next:

            # save the copy immediately after cur
            copy_node = cur.next

            # save the next original node
            # we need it to restore the original list
            next_original = cur.next.next

            # attach the current copy to the copied list
            new_cur.next = copy_node

            # restore the original node's next pointer
            # this removes the copied node from the original chain
            cur.next = next_original

            # connect the current copy to the next copied node
            # the next copy is immediately after next_original
            # if no next original exists, end the copied list
            copy_node.next = next_original.next if next_original else None

            # move to the next original node
            cur = next_original

            # move to the current tail of the copied list
            new_cur = new_cur.next

        return dummy.next
