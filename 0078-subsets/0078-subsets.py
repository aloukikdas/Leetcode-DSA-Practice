class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans=[[]]
        for num in nums:
            new_subset=[]
            for curr_subset in ans:
                new_subset.append(curr_subset+[num])
            ans.extend(new_subset)
        return ans