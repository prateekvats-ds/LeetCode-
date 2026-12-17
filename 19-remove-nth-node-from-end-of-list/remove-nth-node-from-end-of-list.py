# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        fast,slow=head,head
        for i in range(n):
            fast=fast.next
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next
        if fast==None:
            head=head.next
        else:
            slow.next=slow.next.next
        return head
        