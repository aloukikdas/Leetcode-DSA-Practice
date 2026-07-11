class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        if not digits:
            return []
        phone={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        ans=[]
        def backtracking(idx,curr_s):
            if len(curr_s)==len(digits):
                ans.append(curr_s)
                return
            curr_d=digits[idx]
            possible_letters=phone[curr_d]
            for i in possible_letters:
                backtracking(idx+1,curr_s+i)
        backtracking(0,"")
        return ans