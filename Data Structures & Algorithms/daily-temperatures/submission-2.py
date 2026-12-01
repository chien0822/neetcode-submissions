class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res=[0]*(len(temperatures))
        finds=[] #index of finding bigger
        for i in range(len(temperatures)):
            while finds!=[] and temperatures[i]>temperatures[finds[-1]]:
                res[finds[-1]]=i-finds[-1]
                finds.pop()
            finds.append(i)
        return res



        