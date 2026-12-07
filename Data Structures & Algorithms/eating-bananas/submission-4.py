class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r=1,max(piles)
        while l<=r:
            mid=(l+r)//2
            hr=0
            for p in piles:
                hr=hr+(p//mid)
                if p%mid != 0:
                    hr=hr+1

            if hr > h:
                l=mid+1
            else:
                r=mid-1
                best=mid
        return best

