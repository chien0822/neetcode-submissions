# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1==[] and list2==[]:
            return []
        elif list1==[]:
            return list2
        elif list2==[]:
            return list1
        
        dummy = ListNode()
        n1, n2, n=list1, list2, dummy
        while n1 is not None and n2 is not None:
            if n1.val <= n2.val:
                n.next=n1
                n1=n1.next
            else:
                n.next=n2
                n2=n2.next
            n=n.next
        if n1 is not None:
            n.next=n1
        elif n2 is not None:
            n.next=n2

        return dummy.next
        