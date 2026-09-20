class Solution(object):
    def reverseDegree(self, s):
        """
        :type s: str
        :rtype: int
        """
        sum=0
        for i in range(len(s)):
            curr=26-(ord(s[i])-ord('a'))
            sum+=curr*(i+1)
        return sum