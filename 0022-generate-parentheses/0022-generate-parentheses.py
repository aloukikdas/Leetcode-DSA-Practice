class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        ans=[]
        def backtrack(curr_s,open_count,close_count):
            if len(curr_s)==2*n:
                ans.append(curr_s)
                return
            if open_count<n:
                backtrack(curr_s+"(",open_count+1,close_count)
            if close_count<open_count:
                backtrack(curr_s+")",open_count,close_count+1)
        backtrack("",0,0)
        return ans