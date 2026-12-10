# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        the_list = []

        for head in lists:
            cur = head
            while cur:
                the_list.append(cur.val)
                cur = cur.next

        the_list.sort()

        dummy = ListNode(0)
        ptr = dummy
        for val in the_list:
            node = ListNode(val)
            ptr.next = node
            ptr = ptr.next

        return dummy.next