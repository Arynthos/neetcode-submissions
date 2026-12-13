class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        W = 0
        ah = 0

        for ih in height:
            if ih < ah:
                W += ah - ih
            else:
                ah = ih

        ih = 0
        for xh in reversed(height):
            if xh == ah:
                break
            if xh < ih:
                W -= ah - ih
            else:
                ih = xh
                W -= ah - xh

        return W