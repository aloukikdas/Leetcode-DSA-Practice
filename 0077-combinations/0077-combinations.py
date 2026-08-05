class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        ans=[]
        def backtrack(start,curr):
            if len(curr)==k:
                ans.append(list(curr))
                return
            for i in range(start,n+1):
                curr.append(i)
                backtrack(i+1,curr)
                curr.pop()
        backtrack(1,[])
        return ans