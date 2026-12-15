class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        i=0
        j=len(nums)-1
        while i <= j:
            m = (i + j) // 2

            if nums[m] == target:
                return True

            elif nums[i] == nums[m] == nums[j]:
                i += 1
                j -= 1

            elif nums[i] <= nums[m]:
                if nums[i] <= target < nums[m]:
                    j = m - 1
                else:
                    i = m + 1

            else:
                if nums[m] < target <= nums[j]:
                    i = m + 1
                else:
                    j = m - 1

        return False                      

        