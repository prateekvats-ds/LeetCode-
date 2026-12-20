class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        m={}
        res=[]
        for n in nums:
            val=m.get(n,0)+1
            m[n]=val

        for k,v in m.items():
            if v>len(nums)/3:
                res.append(k)
        return res
        