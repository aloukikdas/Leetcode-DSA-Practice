class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        jumps=0
        curr=0
        far=0
        for i in range(len(nums)-1):
            far=max(far,i+nums[i])
            if i==curr:
                jumps+=1
                curr=far
                if curr>=len(nums)-1:
                    break
        return jumps