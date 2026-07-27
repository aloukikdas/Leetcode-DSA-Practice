class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        p1=(nums[-1]-1)*(nums[-2]-1)
        p2=(nums[0]-1)*(nums[1]-1)
        return max(p1,p2)