class Solution:
    def countSubstrings(self, s: str) -> int:
        count=0
        def expand(start,end):
            res=0
            while start>=0 and end<len(s) and s[start] == s[end]:
                res+=1
                start-=1
                end+=1
            return res

        for i in range(len(s)):
            count += expand(i, i)     # Odd
            count += expand(i, i + 1) # Even
            
        return count



        