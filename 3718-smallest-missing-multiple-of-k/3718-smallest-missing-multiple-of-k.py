class Solution(object):
    def missingMultiple(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        if k not in nums:
            return k
        i=2
        while True:
            if k*i not in nums:
                return k*i
            i+=1