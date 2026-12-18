class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s2 or len(s1) > len(s2):
            return  False

        need = [0] * 26
        window = [0] * 26

        for char in s1:
            need[ord(char) - ord('a')] += 1

        for i, char in enumerate(s2):
            window[ord(char) - ord('a')] += 1

            if i >= len(s1):
                window[ord(s2[i- len(s1)]) - ord('a')] -= 1

            if window == need:
                return True

        return False