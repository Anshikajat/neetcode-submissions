# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s=[]
        a=0
        c=head
        while(c):
            s.append(c)
            c=c.next
        if(len(s)<2):
            return    
        c=head
        p=head
        while(c):
            
            b=c
            c=c.next
            if(b in s):
                if(p!=head):
                    p.next=b
                    p=p.next
                p.next=s.pop()
                p=p.next
            else:
                p.next=None
                return    


                                      