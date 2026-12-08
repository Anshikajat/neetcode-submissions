class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s=[]
        r=[]
        for i in range(len(temperatures)-1,-1,-1):
            
            while(s and s[-1][0]<=temperatures[i]):
                s.pop()
            if(s):
                r.append(s[-1][1]-i)
            else:
                r.append(0)
            s.append((temperatures[i],i))   
        return r[::-1]            
        