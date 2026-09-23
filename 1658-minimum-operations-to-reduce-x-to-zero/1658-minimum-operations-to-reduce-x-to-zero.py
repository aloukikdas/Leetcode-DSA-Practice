class Solution(object):
    def minOperations(self, nums, x):
        """
        :type nums: List[int]
        :type x: int
        :rtype: int
        """
        total=0
        for n in nums:
            total+=n
        target=total-x
        if target<0:
            return -1
        if target==0:
            return len(nums)
        maxlen=-1
        left=0;
        winSum=0
        for right in range(len(nums)):
            winSum+=nums[right]
            while winSum>target and left<=right:
                winSum-=nums[left]
                left+=1
            if winSum==target:
                maxlen=max(maxlen,right-left+1)
        if maxlen==-1:
            return -1
        else:
            return len(nums)-maxlen