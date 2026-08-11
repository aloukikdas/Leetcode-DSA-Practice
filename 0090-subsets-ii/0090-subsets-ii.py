class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        ans=[]
        def backtrack(start,curr_path):
            ans.append(list(curr_path))
            for i in range(start,len(nums)):
                if i>start and nums[i]==nums[i-1]:
                    continue
                curr_path.append(nums[i])
                backtrack(i+1,curr_path)
                curr_path.pop()
        backtrack(0,[])
        return ans