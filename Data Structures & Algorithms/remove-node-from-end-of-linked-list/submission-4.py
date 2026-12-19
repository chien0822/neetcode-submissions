# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        last=head
        length=0
        while last:
            last=last.next
            length+=1
        remove=length-n+1 
        dummy=ListNode() #use dummy head to slove case remove==1
        dummy.next=head
        cur=dummy
        pos=0
        for i in range(remove-1):
            #prev=cur(上面要改成remove)
            cur=cur.next
        #prev.next=cur.next
        cur.next = cur.next.next
        return dummy.next