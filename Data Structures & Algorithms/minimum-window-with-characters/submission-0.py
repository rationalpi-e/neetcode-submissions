from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        need = Counter(t)
        window = {}
        required = len(need)
        have = 0

        l = 0
        best_l = 0
        best_len = float('inf')

        for r, c in enumerate(s):
            window[c] = window.get(c, 0) + 1
            if c in need and window[c] == need[c]:
                have += 1

            while required == have:
                if r  - l + 1 < best_len:
                    best_len = r  - l + 1
                    best_l = l

                left_char = s[l]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                l += 1

        return "" if best_len == float('inf') else s[best_l:best_l + best_len]