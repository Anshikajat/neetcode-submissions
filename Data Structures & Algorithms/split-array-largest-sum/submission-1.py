class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        i=max(nums)
        j=sum(nums)
        res=j
        def can(m):
            subarr=0
            c=0
            for i in nums:
                c+=i
                if(c>m):
                    subarr+=1
                    c=i
            return subarr+1<=k        
        while(i<=j):
            m=(i+j)//2
            if(can(m)):
                res=m
                j=m-1
            else:
                i=m+1
        return res            
        