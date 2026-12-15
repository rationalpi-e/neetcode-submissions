class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mydict = defaultdict(int)
        res = 0
        l,r = 0,0


        while r < len(s):
            mydict[s[r]] += 1
            
            if (r - l + 1) -  max(mydict.values()) > k:
                mydict[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res
