class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #find list
        obj=None
        l,r=0,len(matrix)-1
        while l<=r:
            mid=(l+r)//2
            if target < matrix[mid][0]: #smaller than this list
                r=mid-1
            elif target > matrix[mid][-1]: #bigger than this list
                l=mid+1
            elif target >= matrix[mid][0] and target <= matrix[mid][-1]: #in this list
                obj=mid
                if target == matrix[mid][-1] or target == matrix[mid][0]:
                    return True
                l=r+1 #break
        if obj!=None:
            #find if in it
            obj_l,obj_r=0,len(matrix[obj])-1
            while obj_l<=obj_r:
                obj_mid=(obj_l+obj_r)//2
                if target < matrix[obj][obj_mid]:
                    #go left
                    obj_r=obj_mid-1
                elif target > matrix[obj][obj_mid]:
                    #go right
                    obj_l=obj_mid+1
                else:
                    return True          
        return False