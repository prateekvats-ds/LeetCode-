class Solution:
    def trap(self, height: list[int]) -> int:
        start,end=0,len(height)-1
        leftmax,rightmax,maxwater=height[start],height[end],0
        while start<end:
            if height[start]<height[end]:
                if height[start]>leftmax:
                    leftmax=height[start]
                else:
                    maxwater+=(leftmax-height[start])
                start+=1
            else:
                if height[end]>rightmax:
                    rightmax=height[end]
                else:
                    maxwater+=(rightmax-height[end])
                end-=1
        return maxwater
        