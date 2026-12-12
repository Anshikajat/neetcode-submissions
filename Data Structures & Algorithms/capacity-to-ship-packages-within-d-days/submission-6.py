class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        i=max(weights)
        j=0
        
        for s in weights:
            j+=s
        res=j    
        while(i<=j):
            m=(i+j)//2
            p=0
            a=[]
            for s in weights:
               if(p+s>m):
                a.append(p)
                p=0
               p+=s 
         
            if(p!=0):
                a.append(p)   
              
            
            if(len(a)>days):
                i=m+1
            else:
                j=m-1
                res= min(res,m)
        return res           

               

