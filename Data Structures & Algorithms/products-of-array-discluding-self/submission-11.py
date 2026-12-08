class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        k=1
        n=len(nums)
        cnt = 0;
        for i in nums:
            if i==0:
                cnt+=1
            else:
                k*=i;
        if cnt < 1:
            output = [0] *n
            for i in range(n):
                output[i] = int(k/nums[i])
            return output
        elif cnt > 1:
            return [0]*n
        else:
            output = [0] * n
            i=nums.index(0)
            output[i] = k
            return output
        