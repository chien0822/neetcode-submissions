class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res=[]
        for t in tokens:
            if t not in {'+', '-', '*', '/'}:
                res.append(int(t))
            else:
                a=res.pop()
                b=res.pop()
                if t ==  '+':
                    now=b+a
                elif t == '-':
                    now=b-a
                elif t == '*':
                    now=b*a
                elif t == '/':
                    now=int(b/a)
                res.append(now)
        return res[0]