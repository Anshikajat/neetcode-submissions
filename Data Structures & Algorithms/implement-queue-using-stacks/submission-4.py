class MyQueue:

    def __init__(self):
        self.s=[]
        self.s1=[]
    def push(self, x: int) -> None:
        self.s.append(x)

    def pop(self) -> int:
        if(len(self.s1)==0):
            while(self.s):
               self.s1.append(self.s.pop())
        return self.s1.pop()       
    def peek(self) -> int:
        if(len(self.s1)==0):
            while(self.s):
               self.s1.append(self.s.pop())
        return self.s1[-1]


    def empty(self) -> bool:
        if(self.s or self.s1):
            return False
        return True    
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()