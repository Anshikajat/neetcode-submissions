class Solution:
    def decodeString(self, s: str) -> str:
        j=[]
        for i in s:
            a=""
            b=""
            if(i=="]"):
                while j[-1]!="[":
                     a=j.pop()+a
                j.pop() 
                while j and j[-1].isdigit():
                    b=j.pop()+b
                j.append(int(b)*a)        
            else:
                j.append(i)  
        return "".join(j)          
        