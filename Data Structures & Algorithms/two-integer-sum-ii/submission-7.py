class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = set()
        l = [x for x in numbers if not(x in seen or seen.add(x))]
        for i in l:
            if target-i in l: 
                res = [numbers.index(i)+1]
                numbers[numbers.index(i)]=-1001
                res.append(numbers.index(target-i)+1)
                return res
            
            