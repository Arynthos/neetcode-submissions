class Solution:
    def maxArea(self, heights: List[int]) -> int:
        W=[]
        i=0
        j=len(heights)-1
        while(i!=j):
            Area = (j-i) * min(heights[i],heights[j])
            W.append(Area)
            if(heights[i]<heights[j]):
                i+=1
            else:
                j-=1
        return max(W)