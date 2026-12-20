class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        i=0
        j=mountainArr.length()-1
        res=-1
        while(i<=j):
            m=(i+j)//2 
            
            if(mountainArr.get(m)<mountainArr.get(m+1)):
                
                i=m+1
            else:
                j=m-1
        p=i        
        i=0
        j=p

        while(i<=j):
            m=(i+j)//2 
            r=mountainArr.get(m)
            if(r==target):
                return m
            elif(r>target):
                j=m-1
            else:
                
                i=m+1

        if(res==-1):
            i=p+1
            j=mountainArr.length()-1
            while(i<=j):
                m=(i+j)//2
                if(mountainArr.get(m)>target):
                    
                    i=m+1
                elif(mountainArr.get(m)==target):
                    return m    
                else:
                    j=m-1

                                   

                           
        return res                



            

        