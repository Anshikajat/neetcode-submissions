# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        i=1
        j=n
        while(i<=j):
            m=(i+j)//2
            r=guess(m)
            if(r==-1):
                j=m-1
            elif(r==0):
                return m
            else:
                i=m+1  
        return -1 
        