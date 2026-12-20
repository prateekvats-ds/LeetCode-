class Solution:
    def moveZeroes(self, a: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i,j=0,0
        while j<len(a):
            if a[j]!=0:
                a[i],a[j]=a[j],a[i]
                i+=1
            j+=1
        