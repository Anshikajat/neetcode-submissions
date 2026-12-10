class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        s=[]
        p=[]
        for i in range(len(position)):
            p.append((position[i],speed[i]))
        p.sort(reverse=True)    
    
        for i in range(len(p)):
            s.append((target-p[i][0])/p[i][1])
            if(len(s)>=2 and s[-1]<=s[-2]):
                s.pop()
        return len(s)        
            

        