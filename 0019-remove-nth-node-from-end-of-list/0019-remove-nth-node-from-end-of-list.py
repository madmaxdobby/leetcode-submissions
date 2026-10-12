# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy=ListNode()
        dummy.next=head

        first=dummy
        second=dummy

        for i in range(n):
            # print(first.val,end=" ")
            first=first.next
        print()
        while first.next:
            # print(first.val,end=" ")
            # print(second.val,end=" ")
            second=second.next
            first=first.next

            
        second.next = second.next.next
        return dummy.next
            

            

        
        
