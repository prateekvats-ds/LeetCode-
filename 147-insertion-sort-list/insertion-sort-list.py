# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        sorted=ListNode(0)
        while head:
            curr=head
            head=head.next
            prev=sorted
            while prev.next and prev.next.val<curr.val:
                prev=prev.next
            curr.next=prev.next
            prev.next=curr
        return sorted.next
