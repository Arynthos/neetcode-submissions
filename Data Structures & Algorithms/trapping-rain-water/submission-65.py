class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        l_max = height[0]
        r_max = height[r]
        water = 0

        while l < r:
            if l_max < r_max:
                l += 1
                h = height[l]
                if h < l_max:
                    water += l_max - h
                else:
                    l_max = h
            else:
                r -= 1
                h = height[r]
                if h < r_max:
                    water += r_max - h
                else:
                    r_max = h

        return water