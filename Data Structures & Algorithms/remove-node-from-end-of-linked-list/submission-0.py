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
        if remove==1:
            head=head.next
            return head        
        cur=head
        pos=1
        while cur:
            if pos==remove:
                if prev.next.next:
                    prev.next=prev.next.next
                elif prev.next:
                    prev.next=None
                break
            prev=cur
            cur=cur.next
            pos+=1
            
        return head

            

        