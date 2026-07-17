class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        ans=[]
        def backtracking(start,curr_target,curr_combo):
            if curr_target==0:
                ans.append(list(curr_combo))
                return
            if curr_target<0:
                return
            for i in range(start,len(candidates)):
                curr_combo.append(candidates[i])
                backtracking(i,curr_target-candidates[i],curr_combo)
                curr_combo.pop()
        backtracking(0,target,[])
        return ans