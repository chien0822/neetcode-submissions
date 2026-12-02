class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times=[]
        pos_order=sorted(list(zip(position,speed)),reverse=True)
        for p,s in pos_order:
            t=(target-p)/s
            if times==[] or t > times[-1]:
                times.append(t)
        return len(times)
