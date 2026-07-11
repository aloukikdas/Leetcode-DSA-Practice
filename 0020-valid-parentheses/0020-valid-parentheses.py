class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        dict={")":"(","]":"[","}":"{"}
        stack=[]
        for i in range(len(s)):
            if s[i] not in dict:
                stack.append(s[i])
            else:
                if len(stack)==0:
                    return False
                if stack[-1]==dict[s[i]]:
                    stack.pop()
                else:
                    return False
        return len(stack)==0