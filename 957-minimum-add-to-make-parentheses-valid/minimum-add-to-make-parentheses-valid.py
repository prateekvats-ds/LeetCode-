class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        op,clo=0,0
        for c in s:
            if c=='(':
                clo+=1
            else:
                if clo>0:
                    clo-=1
                else:
                    op+=1
                    
        return op+clo
        