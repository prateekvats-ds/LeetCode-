# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head==None or head.next==None:
            return head
        fast,slow,prev=head,head,head
        while fast!=None and fast.next!=None:
            prev=slow
            slow=slow.next
            fast=fast.next.next
        prev.next=None

        l1=self.sortList(head)
        l2=self.sortList(slow)
        return self.mergeTwoLists(l1,l2)

    def mergeTwoLists(self,list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        sorted=ListNode(0)
        curr=sorted
        while list1!=None and list2!=None:
            if list1.val<=list2.val:
                curr.next=list1
                list1=list1.next
                curr=curr.next
            else:
                curr.next=list2
                list2=list2.next
                curr=curr.next
        if list1==None:
            curr.next=list2
        if list2==None:
            curr.next=list1
        return sorted.next
