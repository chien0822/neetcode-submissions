class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        m=max(piles)
        l,r=1,m
        last=0
        while l<=r:
            mid=(l+r)//2
            hr=0
            for p in piles:
                hr=hr+int(p/mid)
                if p%mid != 0:
                    hr=hr+1

            if hr > h:
                l=mid+1
            else:
                r=mid-1
                if last==0:
                    last=hr
                    best=mid
                elif hr>last:
                    best=mid
        return best

