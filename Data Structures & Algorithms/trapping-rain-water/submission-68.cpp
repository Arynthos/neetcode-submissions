class Solution {
public:
    int trap(vector<int>& height) {
        int n = height.size();
        if (n == 0) return 0;

        int W = 0;
        int ah = 0;

        for (int ih : height) {
            if (ih < ah) {
                W += ah - ih;
            } else {
                ah = ih;
            }
        }

        if (height[n - 1] != ah) {
            int rh = 0;
            for (int i = n - 1; height[i] != ah; --i) {
                int xh = height[i];
                if (xh > rh) {
                    rh = xh;
                }
                W -= ah - rh;
            }
        }

        return W;
    }
};