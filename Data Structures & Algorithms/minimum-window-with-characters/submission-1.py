from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        need = Counter(t)
        len_need = len(need)

        window = {}
        best_len = float('inf')
        have = 0
        best_l = 0
        l = 0

        for r, char in enumerate(s):
            window[char] = 1 + window.get(char, 0)
            if char in need and window[char] == need[char]:
                have += 1

            while have == len_need:
                if (r - l + 1) < best_len:
                    best_len = r - l + 1
                    best_l = l

                left_char = s[l]
                window[s[l]] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                l += 1

        return "" if best_len == float('inf') else s[best_l:best_l + best_len]