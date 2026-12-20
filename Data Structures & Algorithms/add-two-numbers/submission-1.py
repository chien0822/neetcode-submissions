# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode()
        n1,n2,n=l1,l2,dummy
        carry=0
        while n1 or n2 or carry:
            v1 = n1.val if n1 else 0
            v2 = n2.val if n2 else 0

            total = v1 + v2 + carry
            carry = (total)//10
            n.next = ListNode(total%10)
            n = n.next

            n1 = n1.next if n1 else None
            n2 = n2.next if n2 else None
        return dummy.next

        