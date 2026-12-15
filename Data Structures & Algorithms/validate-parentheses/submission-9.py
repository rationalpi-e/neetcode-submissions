class Solution:
    def isValid(self, s: str) -> bool:
        mapping  ={'[':']', '(':')', '{':'}'}
        stack = []
        left , right = 0,0

        if len(s) % 2 != 0:
            return False
        for i in range(len(s)):
            if s[i] in mapping:
                stack.append(s[i])
            else:
                if stack and mapping[stack[-1]] != s[i]:
                    return False
                else:
                    if len(stack) != 0:
                        stack.pop()

        return True