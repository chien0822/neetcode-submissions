class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r=0,len(nums)-1
        while l<r:
            m=(l+r)//2
            if nums[l]>nums[r]: 
                if nums[m]>=nums[l]:#min in m,r
                    l=m+1
                else:#min in l,m 
                    r=m
            else: #min in l,m 
                break
        return nums[l]