class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        window = [0] *  26
        need = [0]* 26

        for char in s1:
            need[ord(char) - ord('a')] += 1

        for k , char in enumerate(s2):
            window[ord(char) -  ord('a')] += 1

            if k >=  n1:
                window[ord(s2[k - n1]) - ord('a')] -= 1

            if window == need:
                return True

        return False