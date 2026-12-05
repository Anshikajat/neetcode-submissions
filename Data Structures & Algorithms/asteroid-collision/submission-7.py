class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s=[]
        for i in asteroids:
            while(s and s[-1]>0 and i<0):
                
                a=i+s[-1]
                if(a<0):
                    s.pop()
                elif(a==0):
                    i=0
                    s.pop()
                else:
                    i=0
            if i:
                s.append(i)
        return s                        





        