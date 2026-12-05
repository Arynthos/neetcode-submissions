class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = 0
        for i in strs:
            if n<len(i):
                n=len(i)
        
        lcs=strs[0]
        
        
        for i in range(1,len(strs)):
            while not strs[i].startswith(lcs):
                lcs = lcs[:-1]
                if not lcs:
                    return ""
             

        return lcs










