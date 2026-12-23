# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l=0
        c=head
        while(c):
            c=c.next
            l+=1
        t=l-n
        c=head
        t1=0
        print(t)
        if(t==0):
            return head.next
        while(c):
            t1+=1
            if(t==t1):
            
                c.next=c.next.next
                return head
            c=c.next    

        