class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        subset = set()
        max_l = 0
        l , r = 0,0

        while r < len(s):
            while s[r] in subset:
                subset.remove(s[l])
                l += 1
            subset.add(s[r])
            max_l = max(max_l , r - l  + 1)
            r += 1

        return max_l