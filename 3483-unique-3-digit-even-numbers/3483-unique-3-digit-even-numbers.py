class Solution(object):
    def totalNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: int
        """
        freq = [0] * 10
        for d in digits:
            freq[d] += 1
        count = 0
        for num in range(100, 999, 2):
            hundreds = num // 100
            tens = (num // 10) % 10
            ones = num % 10
            freq[hundreds] -= 1
            freq[tens] -= 1
            freq[ones] -= 1
            if freq[hundreds] >= 0 and freq[tens] >= 0 and freq[ones] >= 0:
                count += 1
            freq[hundreds] += 1
            freq[tens] += 1
            freq[ones] += 1
        return count