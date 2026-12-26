# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        p=None
        l=None
        r=None
        c=head
        h=ListNode()
        p=None
        n=0
        while(c):
            n+=1
            if(n<left):
                if(h.next==None):
                    h.next=c
                    
                l=c 
                c=c.next   
            elif(n>=left and n<=right):
                if(r==None):
                    r=c
                t=c
                c=c.next
                t.next=p
                p=t
            else:
                print(h.val)
                if(l):
                    l.next=p
                if(c):
                    r.next=c
                if(h.next!=None):
                    return h.next
                return p 
        if(h.next!=None):
            l.next=p
            return h.next
        return p                      

        

                             


        