class Solution(object):
    def longestValidParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack=[-1]
        max_len=0
        for i,char in enumerate(s):
            if char=='(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    curr_len=i-stack[-1]
                    max_len=max(max_len,curr_len)
        return max_len