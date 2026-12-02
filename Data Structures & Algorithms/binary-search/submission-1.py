class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)-1
        mid=round((r-l)/2)
        if target in nums:
            while nums[l]!= target and nums[r]!= target and nums[mid]!= target:
                if target>nums[mid]:
                    print("go right")
                    l=mid
                    mid=l+round((r-l)/2)
                elif target<nums[mid]:
                    print("go left")
                    r=mid
                    mid=l+round((r-l)/2)
            if nums[l]== target:
                return l
            elif nums[r]== target:
                return r
            elif nums[mid]== target:
                return mid
        else:
            return -1