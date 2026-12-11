class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        s=-1
        i=0
        j=len(matrix)-1
        while(i<=j):
            m=(i+j)//2
            if(matrix[m][-1]<target):
                i=m+1
            elif(matrix[m][0]>target):
                j=m-1
            else:break
        i=0
        j=len(matrix[m])-1
        while(i<=j):
            p=(i+j)//2
            
            if(matrix[m][p]>target):
                j=p-1
            elif(matrix[m][p]<target):
                i=p+1
            else:
                return True
                
            print(m)
        return False        

                

             
        