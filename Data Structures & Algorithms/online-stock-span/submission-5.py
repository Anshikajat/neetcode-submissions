class StockSpanner:

    def __init__(self):
        self.s=[]

    def next(self, price: int) -> int:
        j=len(self.s)-1
        a=1
        while(self.s and self.s[j][0]<=price):
            a+=self.s[j][1]
            j-=self.s[j][1]
            if(j<0):
                break
        self.s.append((price,a))
        return a
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)