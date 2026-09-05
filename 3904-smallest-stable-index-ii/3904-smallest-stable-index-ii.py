class Solution(object):
    def firstStableIndex(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n=len(nums)
        right_min=[0]*n
        right_min[n-1]=nums[-1]
        for i in range(n-2,-1,-1):
            right_min[i]=min(nums[i],right_min[i+1])
        left_max=-1
        for i in range(n):
            if left_max<nums[i]:
                left_max=nums[i]
            score=left_max-right_min[i]
            if score<=k:
                return i
        return -1