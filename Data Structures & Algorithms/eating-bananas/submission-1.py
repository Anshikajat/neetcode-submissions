class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        i=1
        j=max(piles)
        res=j
        while(i<=j):
            m=(i+j)//2
            ho=0
            for p in piles:
              ho+=math.ceil(float(p) / m)
            
            if(ho>h):
                i=m+1  
            else:
                j=m-1
                res=m    
        return res        
            