class Solution:
    def isValid(self, s: str) -> bool:
        sign = {')': '(', '}':'{', ']':'['}
        stack = []

        for char in s:
            if char in sign:
                check = stack.pop() if stack else '5'
                if check != sign[char]:
                    return False
            else:
                stack.append(char)

        return not stack