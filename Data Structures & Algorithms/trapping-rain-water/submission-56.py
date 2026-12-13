class Solution:
    def trap(self, height: List[int]) -> int:
        idx = height.index(max(height))
        W = 0

        m = 0
        for h in height[:idx]:
            if h < m:
                W += m - h
            else:
                m = h

        m = 0
        for h in height[:idx:-1]:
            if h < m:
                W += m - h
            else:
                m = h

        return W