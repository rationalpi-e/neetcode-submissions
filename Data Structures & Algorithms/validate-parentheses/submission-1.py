class Solution:
    def isValid(self, s: str) -> bool:
        mapping  ={'[':']', '(':')', '{':'}'}

        l = 0
        j = len(s)-1

        while  l < j:
            if mapping[s[l]] != s[j]:
                return False
            l += 1
            j -= 1

        return True