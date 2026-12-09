class FreqStack:

    def __init__(self):
        self.s={}
        self.mc=1
    def push(self, val: int) -> None:
        c=0
        
        for i in self.s:
            if val in self.s[i]:
                c=i
                
        if(c+1 not in self.s):
            self.s[c+1]=[val]
        else:
            self.s[c+1].append(val)
        if(c+1>self.mc):
            self.mc=c+1             

    def pop(self) -> int:
       res=self.s[self.mc].pop()
       if(len(self.s[self.mc])==0):
        self.mc-=1
       return res  
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()