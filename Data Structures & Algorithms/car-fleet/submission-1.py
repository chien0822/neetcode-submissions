class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times=[]
        pos_order=sorted(list(zip(position,speed)))
        for i in range(len(position)-1,-1,-1):
            t=(target-pos_order[i][0])/pos_order[i][1]
            if times==[] or t > times[-1]:
                times.append(t)
        return len(times)
