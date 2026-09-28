class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        curr=0
        maxx=0
        for c in s:
            if c=='(':
                curr+=1
                if curr>maxx:
                    maxx=curr
            elif c==')':
                curr-=1
        return maxx