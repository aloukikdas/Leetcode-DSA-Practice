class Solution(object):
    def lexGreaterPermutation(self, s, target):
        """
        :type s: str
        :type target: str
        :rtype: str
        """
        n = len(s)
        freq = [0] * 26
        for char in s:
            freq[ord(char) - 97] += 1
        max_p = 0
        for i in range(n):
            idx = ord(target[i]) - 97
            if freq[idx] > 0:
                freq[idx] -= 1
                max_p += 1
            else:
                break
        if max_p == n:
            max_p -= 1
            freq[ord(target[max_p]) - 97] += 1
        for p in range(max_p, -1, -1):
            target_char_idx = ord(target[p]) - 97
            chosen_char_idx = -1
            for i in range(target_char_idx + 1, 26):
                if freq[i] > 0:
                    chosen_char_idx = i
                    break
            if chosen_char_idx != -1:
                freq[chosen_char_idx] -= 1
                res = []
                res.append(target[:p])
                res.append(chr(chosen_char_idx + 97))
                for i in range(26):
                    if freq[i] > 0:
                        res.append(chr(i + 97) * freq[i])
                        
                return "".join(res)
            if p > 0:
                freq[ord(target[p-1]) - 97] += 1
                
        return ""