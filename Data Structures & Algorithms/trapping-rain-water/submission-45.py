class Solution:
    def trap(self, height: List[int]) -> int:
        W = 0
        ah = 0

        for ih in height:
            if ih < ah:
                W += ah - ih
            else:
                ah = ih

        if ih != ah:
            rh = 0
            for xh in reversed(height):
                if xh == ah:
                    break
                if xh > rh:
                    rh = xh
                W -= ah - rh

        return W