class MinStack:

    def __init__(self):
        self.s=[]
        self.s1=[]
    def push(self, x: int) -> None:
        self.s.append(x)
        if(self.s1 and self.s1[-1]>x):
            self.s1.append(x)
        elif(self.s1 and self.s1[-1]<=x):
            self.s1.append(self.s1[-1])
        else:
             self.s1.append(x)   
    def pop(self) -> None:
        self.s1.pop()
        return self.s.pop()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.s1[-1]
