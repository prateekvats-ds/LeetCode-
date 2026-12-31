class Solution:
    def calculate(self, s: str) -> int:
        stack=[]
        res,num,sign=0,0,1
        for i in range(len(s)):
            c=s[i]
            if c.isdigit():
                num=10*num+int(c)
            elif c=='':
                continue
            elif c=='+':
                res+=num*sign
                num=0
                sign=1
            elif c=='-':
                res+=num*sign
                num=0
                sign=-1
            elif c=='(':
                stack.append(res)
                stack.append(sign)
                res=0
                sign=1
            elif c==')':
                res+=num*sign
                res*=stack.pop()
                res+=stack.pop()
                num=0
                sign=1
        return res+num*sign                
        