class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min=prices[0]
        max=0
        n=0
        for i in prices:
            if(i<min):
                min=i
                max=i
            else:
                if(i>max):
                    max=i
                if(max-min>n):
                    n=max-min
        return n