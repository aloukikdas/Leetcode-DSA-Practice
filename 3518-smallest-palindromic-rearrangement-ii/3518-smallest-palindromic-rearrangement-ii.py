class Solution(object):
    def smallestPalindrome(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        freq = [0] * 26
        for char in s:
            freq[ord(char) - ord('a')] += 1
        left_counts = [0] * 26
        mid_char = ""
        left_len = 0
        for i in range(26):
            if freq[i] % 2 != 0:
                mid_char = chr(i + ord('a'))
            left_counts[i] = freq[i] // 2
            left_len += left_counts[i]
        def get_permutations(counts):
            max_c = max(counts)
            if max_c == 0:
                return 1
            total = max_c
            ways = 1
            max_skipped = False
            for c in counts:
                if c == max_c and not max_skipped:
                    max_skipped = True
                    continue
                if c == 0:
                    continue
                for i in range(1, c + 1):
                    total += 1
                    ways = (ways * total) // i
                    if ways > 10000000:
                        return 10000000
            return ways
        if get_permutations(left_counts) < k:
            return ""
        left_half = []
        for _ in range(left_len):
            for i in range(26):
                if left_counts[i] == 0:
                    continue
                left_counts[i] -= 1
                perms = get_permutations(left_counts)
                if perms >= k:
                    left_half.append(chr(i + ord('a')))
                    break
                else:
                    k -= perms
                    left_counts[i] += 1
                    
        ans_left = "".join(left_half)
        return ans_left+mid_char+ans_left[::-1]