# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow,fast=head,head

        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        pre=None
        while slow:
            next_node=slow.next
            slow.next=pre
            pre=slow
            slow=next_node
        maxVal=0
        while pre:
            maxVal=max(maxVal,pre.val+head.val)
            head=head.next
            pre=pre.next

        return maxVal
        

