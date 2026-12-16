class TimeMap:

    def __init__(self):
        self.d={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if(key in self.d):
            self.d[key].append((timestamp,value))
        else:
            self.d[key]=[]
            self.d[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
      if(key not in self.d):
        return ""  
      i=0
      j=len(self.d[key])-1
      res=""
      while(i<=j):
        m=(i+j)//2
        if(self.d[key][m][0]<=timestamp):
            res=self.d[key][m][1]
            i=m+1
        else:
            j=m-1    
        
     
      return res  
        
