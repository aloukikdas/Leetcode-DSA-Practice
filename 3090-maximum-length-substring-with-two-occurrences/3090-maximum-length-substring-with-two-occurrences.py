class Solution(object):
    def maximumLengthSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        freq = {}
        left = 0
        max_len = 0
        for right in range(len(s)):
            char = s[right]
            freq[char] = freq.get(char, 0) + 1
            while freq[char] > 2:
                left_char = s[left]
                freq[left_char] -= 1
                left += 1
            current_window_size = right - left + 1
            if current_window_size > max_len:
                max_len = current_window_size
        return max_len