class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            n=nums[i]
            summ=0
            while n>0:
                digit=n%10
                summ+=digit
                n//=10
            if summ==i:
                return i
        return -1