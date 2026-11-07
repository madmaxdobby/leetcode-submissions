# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head:
            return None

        slow,fast=head,head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        print(slow.val)
        pre=None
        while slow:
            next_node=slow.next
            slow.next=pre
            pre=slow
            slow=next_node


        while pre.next:
            next_head=head.next
            next_pre=pre.next
            head.next=pre
            pre.next=next_head
            pre=next_pre
            head=next_head
