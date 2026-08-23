class Solution(object):
    def sumGame(self, num):
        """
        :type num: str
        :rtype: bool
        """
        n = len(num)
        half = n // 2
        
        left_sum, right_sum = 0, 0
        left_q, right_q = 0, 0
        
        # Tally up the left half
        for i in range(half):
            if num[i] == '?':
                left_q += 1
            else:
                left_sum += int(num[i])
        for i in range(half, n):
            if num[i] == '?':
                right_q += 1
            else:
                right_sum += int(num[i])
        if (left_q + right_q) % 2 != 0:
            return True
        if (left_sum - right_sum) * 2 == (right_q - left_q) * 9:
            return False
        return True