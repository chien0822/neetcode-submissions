class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #find list
        obj=None
        l,r=0,len(matrix)-1
        while l<=r:
            mid=(l+r)//2
            print("find obj:",l,r,mid)
            if target < matrix[mid][-1]:
                r=mid-1
                if target > matrix[mid][0]:
                    obj=mid
                elif target == matrix[mid][0]:
                    return True
            elif target > matrix[mid][-1]:
                l=mid+1
            elif target == matrix[mid][-1]:
                return True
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