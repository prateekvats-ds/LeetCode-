class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        m={}
        for n in nums:
            val=m.get(n,0)+1
            if val>len(nums)//2:
                return n
            else:
                m[n]=val