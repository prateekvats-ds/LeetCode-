class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        m={}
        for n in nums:
            val=m.get(n,0)+1
            m[n]=val
        return sum(n for n, count in m.items() if count == 1)
        