class Solution:
    def trap(self, height: List[int]) -> int:
        W=0
        a = 0
        i=0
        H=len(height)
        ah= height[a]

        
        for i in range(a+1,H):
            ah= height[a]
            ih= height[i]
            if (ih<ah):
                W+=(ah-ih)
            else:
                a=i

        if(i==H-1 and a!=i):
            for x in range(H-1,a,-1):
                xh=height[x]
                ih= height[i]
                if(xh<ih):
                    W-= ah - ih
                else:
                    W-= ah - xh
                    i=x



            
            
                 
                  
          
        return W
