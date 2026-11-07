# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        a=[]
        curr=head
        while curr:
            a.append(curr.val)
            curr=curr.next
        i=0
        j=len(a)-1
        while i<j:
            if a[j]!=a[i]:
                return False
            i+=1
            j-=1
        return True
        