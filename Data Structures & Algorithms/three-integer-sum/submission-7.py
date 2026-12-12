class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        o = []
        nums.sort()
        for i in range(len(nums)):
            j = i-1
            k = i+1
            while(j!=-1 and k!=len(nums)):
                ts= nums[i] + nums[j] + nums[k]
                if ts < 0:
                    k+=1
                elif ts > 0:
                    j-=1
                else:
                    if [nums[i], nums[j], nums[k]] not in o:
                        o.append([nums[i], nums[j], nums[k]])
                    j-=1
                    k+=1

                
        return o