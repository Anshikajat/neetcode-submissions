class Solution:
    def findMin(self, nums: List[int]) -> int:
        i=0
        j=len(nums)-1
        r=max(nums)
        while(i<=j):
            if(nums[i]<nums[j]):
                r=min(r,nums[i])
                break
            m=(i+j)//2
            r=min(r,nums[m])
            if(nums[m]>=nums[i]):
                i=m+1
        
            else:
               j=m-1
        return r             

        