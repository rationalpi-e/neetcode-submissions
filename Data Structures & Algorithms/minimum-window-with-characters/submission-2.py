class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s or len(s) < len(t):
            return ""

        need = collections.Counter(t)
        len_need = len(need)
        window = {}
        have = 0

        best_l = 0
        best_len = float('inf')
        l = 0

        for r, char in enumerate(s):
            window[char] = 1 + window.get(char, 0)
            if char in need and window[char] == need[char]:
                have += 1

            while have == len_need:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l

                left_char = s[l]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                l += 1

        return "" if best_len == float('inf') else s[best_l: best_l+ best_len]