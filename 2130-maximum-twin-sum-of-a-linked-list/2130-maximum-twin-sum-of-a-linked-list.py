# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow,fast=head,head
        max_val=0
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        
        pre=None
        while slow:
            next_node=slow.next
            slow.next=pre
            pre=slow
            slow=next_node

        while pre:
            max_val=max(max_val,pre.val+head.val)
            pre=pre.next
            head=head.next

        return max_val
        
