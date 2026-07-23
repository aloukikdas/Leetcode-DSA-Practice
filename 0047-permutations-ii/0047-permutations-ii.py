class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans=[]
        nums.sort()
        n=len(nums)
        used=[False]*n
        def backtrack(path):
            if len(nums)==len(path):
                ans.append(list(path))
                return
            for i in range(n):
                if used[i]:
                    continue
                if i>0 and nums[i]==nums[i-1] and not used[i-1]:
                    continue
                used[i]=True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                used[i]=False
        backtrack([])
        return ans
                