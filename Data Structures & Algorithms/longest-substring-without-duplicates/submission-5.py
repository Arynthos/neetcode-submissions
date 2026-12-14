class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c = 0
        l = 0
        sr = set()

        for i in range(len(s)):
            while s[i] in sr:
                sr.discard(s[l])
                l += 1

            sr.add(s[i])
            c = max(c, i - l + 1)

        return c