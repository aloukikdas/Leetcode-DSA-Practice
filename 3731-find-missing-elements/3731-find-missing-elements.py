class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        """
        nums.sort()
        MAX=nums[-1]
        MIN=nums[0]
        ans=[]
        for i in range(MIN+1,MAX):
            if i not in nums:
                ans.append(i)
        return ans"""
        ans=[]
        if not nums:
            return ans
        MAX=nums[0]
        MIN=nums[0]
        s=set()
        for num in nums:
            if num<MIN:
                MIN=num
            if num>MAX:
                MAX=num
            s.add(num)
        for i in range(MIN+1,MAX):
            if i not in s:
                ans.append(i)
        return ans