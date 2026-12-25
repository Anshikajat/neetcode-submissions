# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        c1=l1
        c2=l2
        s1=""
        s2=""
        while(c1 and c2):
            print("jj")
            s1+=str(c1.val)
            s2+=str(c2.val)
            c1=c1.next
            c2=c2.next
        while(c1):
            s1+=str(c1.val)
            c1=c1.next
        while(c2):
            s2+=str(c2.val)
            c2=c2.next        
        a=int(s1[::-1])+int(s2[::-1])
        s=str(a)
        h=None
        t=None
        for i in range(len(s)-1,-1,-1):
            print("iiii")
            node=ListNode(int(s[i]),None)
            if(h==None):
                h=node
                t=h
            else:    
                t.next=node
                t=t.next
        return h        


        