class Solution:
    def isValid(self, s: str) -> bool:
        if(len(s)==1):
            return False
        a=[]
        for i in s:
            if(i=="[" or i=="(" or i=="{"):
                a.append(i)
            else: 
                if(len(a)==0):
                    return False   
                elif( i==")" and a.pop()!="("):
                    return False
                elif(i=="}" and a.pop()!="{"): 
                    return False
                else:
                    if(i=="]" and a.pop()!="["):
                       return False 
        print(a)                         
        if(a):
            return False
        return True        

            
        