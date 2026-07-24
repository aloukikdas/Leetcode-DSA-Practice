class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        if n<0:
            x=1.0/x
            n=-n
        ans=1.0
        curr_pow=n
        while curr_pow>0:
            if curr_pow%2==1:
                ans*=x
            x*=x
            curr_pow//=2
        return ans