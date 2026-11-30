class Solution:
    def isValid(self, s: str) -> bool:
        cha_pair={')':'(',']':'[','}':'{'}
        p_stack=[]

        for i in s:
            if i in cha_pair.values():
                p_stack.append(i)
            else:
                if p_stack!=[] and cha_pair[i] == p_stack[-1]:
                    p_stack.pop()
                else:
                    return False
        return p_stack == []        