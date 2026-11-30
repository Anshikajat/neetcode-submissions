class Solution:
    def calPoints(self, operations: List[str]) -> int:
        a=[]
        for i in range(len(operations)):
            if(operations[i]=="+"):
                b=a[len(a)-1]
                c=a[len(a)-2]
                a.append(b+c)
            elif(operations[i]=="C"):
                a.pop()
            elif(operations[i]=="D"):
                a.append(2*a[len(a)-1])
            else:
                a.append(int(operations[i])) 
        res=0
        for i in a:
            res+=i
        return res                     
        