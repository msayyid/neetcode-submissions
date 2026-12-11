# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        ptr = dummy

        cur = head
        while cur:
            temp = cur
            counter = 0

            # find k nodes 
            k_start = cur
            while temp:
                prev_temp = temp
                counter += 1
                temp = temp.next

                if counter == k:
                    prev_temp.next = None
                    break

            if counter == k:
                prev = None
                group_tail = k_start
                while k_start:
                    next_node = k_start.next
                    k_start.next = prev
                    prev = k_start
                    k_start = next_node

                ptr.next = prev
                ptr = group_tail

            else:
                ptr.next = k_start
            # ptr = group_tail

            cur = temp
        return dummy.next
