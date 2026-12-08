class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        k=1
        cnt = 0;
        for i in nums:
            if i==0:
                cnt+=1
            else:
                k*=i;
        if cnt > 1:
            return [0]*len(nums)
        else:
            output = [k] * len(nums)
            for i in range(len(nums)):
                if nums[i]==0:
                    output = [0] * len(nums)
                    output[i] = k
                    return output
                else:
                    output[i] = int(k/nums[i])
            return output
