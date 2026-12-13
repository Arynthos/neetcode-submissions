class Solution:
    def trap(self, height: List[int]) -> int:
        W=0
        a = 0
        i=0
        H=len(height)
        ah= height[a]

        
        for i in range(a+1,H):
            ih= height[i]
            if (ih<ah):
                W+=(ah-ih)
            else:
                a=i
                ah= height[a]

        if(i==H-1 and a!=i):
            for x in range(H-1,a,-1):
                xh=height[x]
                if(xh<ih):
                    W-= ah - ih
                else:
                    W-= ah - xh
                    i=x
                    ih= height[i]
        return W
