class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        o = []
        seen = {} 
        
        for i in strs:
            key = "".join(sorted(i))
            if key in seen:
                idx = seen[key]
                o[idx].append(i)
            else:
                seen[key] = len(o)
                o.append([i])

        return o