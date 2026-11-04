# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0,head)
        curr=head
        pre=dummy

        while curr and curr.next:
            if curr.val==curr.next.val:
                num=curr.val
                while curr and curr.val==num:
                    curr=curr.next

                pre.next=curr
            else:
                pre=curr
                curr=curr.next
        return dummy.next
            