class Solution(object):
    def lexPalindromicPermutation(self, s, target):
        """
        :type s: str
        :type target: str
        :rtype: str
        """
        n = len(s)
        freq = Counter(s)
        if sum(1 for v in freq.values() if v % 2 != 0) > 1:
            return ""
        half_freq = [0] * 26
        mid_char = ""
        for char, count in freq.items():
            half_freq[ord(char) - 97] = count // 2
            if count % 2 != 0:
                mid_char = char
        M = n // 2
        max_p = 0
        temp_freq = half_freq[:]
        for i in range(M):
            c_idx = ord(target[i]) - 97
            if temp_freq[c_idx] > 0:
                temp_freq[c_idx] -= 1
                max_p += 1
            else:
                break
        if max_p == M:
            left_half = target[:M]
            pal = left_half + mid_char + left_half[::-1]
            if pal > target:
                return pal
        start_p = min(max_p, M - 1)
        for p in range(start_p, -1, -1):
            target_idx = ord(target[p]) - 97
            avail = half_freq[:]
            for i in range(p):
                avail[ord(target[i]) - 97] -= 1
            chosen_idx = -1
            for i in range(target_idx + 1, 26):
                if avail[i] > 0:
                    chosen_idx = i
                    break
            if chosen_idx != -1:
                avail[chosen_idx] -= 1
                left_half_list = [target[:p], chr(chosen_idx + 97)]
                for i in range(26):
                    if avail[i] > 0:
                        left_half_list.append(chr(i + 97) * avail[i])
                left_half = "".join(left_half_list)
                return left_half + mid_char + left_half[::-1]
        return ""