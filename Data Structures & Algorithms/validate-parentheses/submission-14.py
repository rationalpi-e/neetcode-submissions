class Solution:
    def isValid(self, s: str) -> bool:
        mapping  = {")": "(", "}": "{", "]": "["}
        stack = []

        for char in s:
            if char not in mapping:
                stack.append(char)
            else:
                maped = stack.pop() if stack else '#'
                if  mapping[char] != maped:
                    return False

        return True