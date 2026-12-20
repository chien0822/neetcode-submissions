class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen={}
        for n in nums:
            if n not in seen:
                seen[n]=1
            else:
                return n