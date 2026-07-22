class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        ans=[]
        def backtrack(path):
            if len(path)==len(nums):
                ans.append(list(path))
                return
            for n in nums:
                if n not in path:
                    path.append(n)
                    backtrack(path)
                    path.pop()
        backtrack([])
        return ans