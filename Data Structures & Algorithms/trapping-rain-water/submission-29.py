from itertools import accumulate

class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        return (
            sum(accumulate(height, max))
            + sum(accumulate(reversed(height), max))
            - len(height) * max(height)
            - sum(height)
        )