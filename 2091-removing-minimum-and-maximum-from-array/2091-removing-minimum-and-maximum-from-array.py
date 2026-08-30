class Solution(object):
    def minimumDeletions(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        max_index=nums.index(max(nums))
        min_index=nums.index(min(nums))
        left=min(max_index,min_index)
        right=max(max_index,min_index)
        delete_f=right+1
        delete_b=n-left
        delete_both=(left+1)+(n-right)
        return min(delete_f,delete_b,delete_both)

            
