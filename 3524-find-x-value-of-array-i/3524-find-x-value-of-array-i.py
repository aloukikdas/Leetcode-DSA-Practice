class Solution(object):
    def resultArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        res = [0] * k
        count = [0] * k
        for num in nums:
            val = num % k
            next_count = [0] * k
            next_count[val] += 1
            for r in xrange(k):
                if count[r] > 0:
                    next_count[(r * val) % k] += count[r]
            for r in xrange(k):
                res[r] += next_count[r]
            count = next_count
        return res