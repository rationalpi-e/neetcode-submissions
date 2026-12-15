class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mydict = defaultdict(int)
        res = 0
        l,r = 0,0

        for char in s:
            mydict[char] += 1

        while r < len(s):
            if (r - l + 1) -  max(mydict.values()) > k:
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res
