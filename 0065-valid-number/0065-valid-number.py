class Solution(object):
    def isNumber(self, s):
        """
        :type s: str
        :rtype: bool
        """
        digit=False
        dot=False
        exp=False
        for i,char in enumerate(s):
            if char.isdigit():
                digit=True
            elif char in ['+','-']:
                if i>0 and s[i-1] not in ['e','E']:
                    return False
            elif char=='.':
                if dot or exp:
                    return False
                dot=True
            elif char in ['e','E']:
                if exp or not digit:
                    return False
                exp=True
                digit=False
            else:
                return False
        return digit