"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        h=None
        c=head
        temp=h
        d={}
        p=0
        while(head):
            node=Node(head.val,None,None)
            if(head not in d):
                d[head]=node
                
               
            if(h==None):
                h=node
                temp=node
            else:
                temp.next=node
                temp=temp.next
            head=head.next 
        for i in d:
            d[i].random = d.get(i.random)   
        return h    




        