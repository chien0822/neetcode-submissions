class MinStack:

    def __init__(self):
        self.s=[]
        self.mins=[] #min till this round(include)

    def push(self, val: int) -> None:
        self.s.append(val)
        if self.mins == [] or val <= self.mins[-1]:
            self.mins.append(val)

    def pop(self) -> None:
        if self.s[-1] == self.mins[-1]:
            self.mins.pop()
        self.s.pop()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.mins[-1]
        
