class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort()
        MAX=nums[-1]
        MIN=nums[0]
        ans=[]
        for i in range(MIN+1,MAX):
            if i not in nums:
                ans.append(i)
        return ans