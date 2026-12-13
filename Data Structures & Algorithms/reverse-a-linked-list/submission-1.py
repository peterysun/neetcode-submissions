# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head;
        stor = []
        while curr:
            stor.append(curr)
            curr = curr.next
        x=1
        for i in stor:
            if x == len(stor):
                stor[0].next = None
                return stor[len(stor)-1]
            stor[len(stor)-x].next = stor[len(stor)-x-1]
            x+=1
        