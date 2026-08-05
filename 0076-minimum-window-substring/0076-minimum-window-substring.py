class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if not t or not s:
            return ""
        req_counts = {}
        for char in t:
            req_counts[char] = req_counts.get(char, 0) + 1
        required = len(req_counts)
        formed = 0
        window_counts = {}
        best_window = (float('inf'), 0, 0)
        left = 0
        for right in range(len(s)):
            char = s[right]
            window_counts[char] = window_counts.get(char, 0) + 1
            if char in req_counts and window_counts[char] == req_counts[char]:
                formed += 1
            while left <= right and formed == required:
                char_left = s[left]
                if (right - left + 1) < best_window[0]:
                    best_window = (right - left + 1, left, right)
                window_counts[char_left] -= 1
                if char_left in req_counts and window_counts[char_left] < req_counts[char_left]:
                    formed -= 1
                left += 1
        return "" if best_window[0] == float('inf') else s[best_window[1] : best_window[2] + 1]