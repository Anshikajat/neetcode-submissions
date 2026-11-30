class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        a=[]
        b=[]
        l=0
        for i in range(len(nums)):
            while(a and nums[a[len(a)-1]]<nums[i]):
                    a.pop()
            a.append(i) 
            if(i-l+1==k):
                b.append(nums[a[0]])
                l+=1
                while(a and a[0]<l):
                    a.pop(0)
        return b               

        