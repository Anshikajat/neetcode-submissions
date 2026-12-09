class Solution:
    def simplifyPath(self, path: str) -> str:
        s=[]
        a=""
        path=path+"/"
        for i in path:
           
            if(i=='/'):
                if(a==".."):
                    a=""
                    if s:
                      s.pop()
                    
                elif(a==""):
                    continue
                elif(a=="."):
                    a="" 
                    continue   
                else:
                    s.append(a)
                    a=""
            else:
                a+=i
            print(i)
        return "/"+"/".join(s)                       
        