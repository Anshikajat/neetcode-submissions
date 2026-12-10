class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        s=[]
        m=0
        for i in range(len(heights)):
            st=i
            while(s and s[-1][1]>heights[i]):
                w,h=s.pop()
                m=max(m,h*(i-w))
                st=w
            s.append((st,heights[i]))  
        for i in range(len(s)):
            m=max(m,s[i][1]*(len(heights)-s[i][0]))
        return m    


        