class Solution:
    def mySqrt(self, x: int) -> int:
        
        i=1
        j=x
        while(i<=j):
            m=(i+j)//2
            if(m*m<x):
                i=m+1
            elif(m*m==x):
                return m
            else:
                j=m-1  
        return i-1