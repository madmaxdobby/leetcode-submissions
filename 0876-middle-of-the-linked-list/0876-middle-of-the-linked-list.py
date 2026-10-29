# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr=head
        curr2=curr
        while curr2 and curr2.next:
            curr=curr.next
            curr2=curr2.next.next
        return curr