class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(0,len(nums)):
            op = nums[:]
            op[i] = (target+1)*2
            if (target-nums[i]) in op:
                return [i,op.index(target-nums[i])]
        return [0]




