# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        slow,fast=head,head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next

        pre=None
        while slow :
            next_node=slow.next
            slow.next=pre
            pre=slow
            slow=next_node
        curr=head
        while pre and curr:
            if curr.val != pre.val:
                return False
            curr=curr.next
            pre=pre.next
        
        return True
