class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charset = {}
        maxReplace = 0

        l = r = 0
        while r < len(s):
            charset[s[r]] = 1 + charset.get(s[r], 0)

            while (r - l + 1) - max(charset.values()) > k:
                charset[s[l]] -= 1
                l += 1

            maxReplace = max(r - l + 1 , maxReplace)
            r += 1
        return maxReplace