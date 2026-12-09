class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n=1
        m=1
        nums=sorted(set(nums))
        for i in range(0,len(nums)-1):
            if nums[i] == nums[i+1] - 1 :
                n+=1
                
            else:
                n=1
                print(nums[i] )
            if m<n:
                m=n
            
        if len(nums)==0:
            return 0
        return m