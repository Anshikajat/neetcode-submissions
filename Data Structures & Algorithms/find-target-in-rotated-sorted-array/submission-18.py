class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i=0
        j=len(nums)-1
        while(i<=j):
            m=(i+j)//2
            print(m)
            if(nums[m]==target):
                return m
            elif(nums[m]<target and nums[i]>nums[j]):
                if(nums[i]>nums[m] and target>=nums[i]):
                    j=m-1
                else:
                    i=m+1
            elif(nums[i]<nums[j]):
                if(nums[m]<target):
                    i=m+1
                else:
                    j=m-1            
            else:
                if(target<nums[i] and nums[i]<=nums[m]):
                    i=m+1
            
                    
                else:
                    j=m-1
        return -1                            

                    
        