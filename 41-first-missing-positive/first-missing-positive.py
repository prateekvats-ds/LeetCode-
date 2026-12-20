class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        i,length=0,len(nums)
        while i<len(nums):
            n=nums[i]
            correct_index=n-1
            if n>0 and n<=length and n!=nums[correct_index]:
                nums[i],nums[correct_index]=nums[correct_index],nums[i]
            else:
                i+=1
        for i in range(length):
            if i+1!=nums[i]:
                return i+1
        return length+1