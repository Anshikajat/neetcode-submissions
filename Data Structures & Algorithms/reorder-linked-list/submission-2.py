# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        f=head.next
        s=head
        c=head
        while(f and f.next):
            f=f.next.next
            s=s.next
        second=s.next
        p=s.next=None
        while(second):
            t= second.next
            second.next=p
            p=second
            second=t
        second=p
        f=head
        while(second):
            t=f.next
            t2=second.next
            f.next=second
            second.next=t
            second=t2
            f=t


        