class Solution:
    def maxArea(self, heights: List[int]) -> int:
        W=0
        i=0
        j=len(heights)-1
        while(i!=j):
            h1=heights[i]
            h2=heights[j]
            if h1 < h2:
                Area = (j - i) * h1
            else:
                Area = (j - i) * h2

            if(Area>W):
                W=Area
            if(h1<h2):
                i+=1
                while heights[i] <h1:
                    i+=1
            else:
                j-=1
                while heights[j] <h2:
                    j-=1
        return W