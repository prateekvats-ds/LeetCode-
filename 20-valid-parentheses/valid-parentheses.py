class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2==1:
            return False
        l=[]
        for c in s:
            if c=='(' or c=='{' or c=='[':
                l.append(c)
            else:
                if len(l)==0:
                    return False
                op=l.pop()

                if op =='(' and c!=')' or op=='{' and c!='}' or op=='[' and c!=']':
                    return False

        return len(l)==0
        