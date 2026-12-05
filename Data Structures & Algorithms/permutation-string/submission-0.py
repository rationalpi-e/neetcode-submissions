class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        need = [0] * 26
        window = [0] *  26

        k = len(s1)
        for char in s1:
            need[ord(char) - ord('a')] += 1

        for i , char in enumerate(s2):
            window[ord(char) - ord('a')] += 1

            if i >= k:
                window[ord(s2[i-k]) - ord('a')] -= 1

            if window == need:
                return True

        return  False