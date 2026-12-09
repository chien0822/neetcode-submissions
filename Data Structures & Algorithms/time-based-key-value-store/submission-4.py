class TimeMap:

    def __init__(self):
        self.tmap={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.tmap:
            self.tmap[key]=[[value,timestamp]]
        else:
            self.tmap[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.tmap:
            return ""

        l,r,res=0,len(self.tmap[key])-1,""
        while l<=r:
            m=(l+r)//2
            if timestamp >= self.tmap[key][m][1]:
                l=m+1
                res=self.tmap[key][m][0]
            else:
                r=m-1
        return res
