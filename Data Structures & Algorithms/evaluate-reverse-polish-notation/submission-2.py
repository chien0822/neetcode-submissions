class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res=[]
        for i in range(len(tokens)):
            if tokens[i] !=  '+' and tokens[i] != '-' and tokens[i] != '*' and tokens[i] != '/':
                res.append(int(tokens[i]))
            elif tokens[i] ==  '+':
                now=res[-2]+res[-1]
                res.pop()
                res.pop()
                res.append(now)
            elif tokens[i] == '-':
                now=res[-2]-res[-1]
                res.pop()
                res.pop()
                res.append(now)
            elif tokens[i] == '*':
                now=res[-2]*res[-1]
                res.pop()
                res.pop()
                res.append(now)
            elif tokens[i] == '/':
                now=int(res[-2]/res[-1])
                res.pop()
                res.pop()
                res.append(now)
        return res[0]