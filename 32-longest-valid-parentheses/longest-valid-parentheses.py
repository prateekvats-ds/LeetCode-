class Solution:
    def longestValidParentheses(self, s: str) -> int:
        l=[-1]
        maxLen=0
        for i in range(len(s)):
            c=s[i]
            if c=='(':
                l.append(i)
            else:
                l.pop()
                if len(l)==0:
                    l.append(i)
                else:
                    maxLen=max(maxLen,i-l[-1])
        return maxLen
        