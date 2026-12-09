class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s2 or len(s2) < len(s1):
            return False

        window = [0] *26
        need = [0] * 26

        for char  in s1:
            need[ord(char) - ord('a')] += 1

        for k , char in enumerate(s2):
            window[ord(char) - ord('a')] += 1

            if k >= len(s1):
                window[ord(s2[k - len(s1)]) - ord('a')] -= 1

            if window == need:
                return True

        return False