# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head,head
        while fast and fast.next and fast.next.next:
            slow=slow.next
            fast=fast.next.next
        #slow.next is the head of list need to be reverse
        prev=None
        head2=slow.next
        slow.next=None
        while head2:
            nxt2=head2.next
            head2.next=prev
            prev=head2
            head2=nxt2
        #prev is the head of the reverse list
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next =tmp1
            first, second = tmp1, tmp2