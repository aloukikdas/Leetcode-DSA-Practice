class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        """
        ans=[]
        candidates.sort()
        def backtracking(start,curr_target,curr_combo):
            if curr_target==0:
                ans.append(list(curr_combo))
                return
            if curr_target<0:
                return
            for i in range(start,len(candidates)):
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                curr_combo.append(candidates[i])
                backtracking(i+1,curr_target-candidates[i],curr_combo)
                curr_combo.pop()
        backtracking(0,target,[])
        return ans
        """
        ans=[]
        ds=[]
        candidates.sort()
        def findCombo(start,target):
            if target==0:
                ans.append(ds[:])
                return
            for i in range(start,len(candidates)):
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>target:
                    break
                ds.append(candidates[i])
                findCombo(i+1,target-candidates[i])
                ds.pop()
        findCombo(0,target)
        return ans