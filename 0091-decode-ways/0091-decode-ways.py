class Solution(object):
    def numDecodings(self, s):
        """
        :type s: str
        :rtype: int
        """
        if not s or s[0]=='0':
            return 0
        p1=1
        p2=1
        for i in range(1,len(s)):
            curr=0
            if s[i]!='0':
                curr+=p1
            two_digit=int(s[i-1:i+1])
            if 10<=two_digit<=26:
                curr+=p2
            p2=p1
            p1=curr
        return p1