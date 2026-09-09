class Solution(object):
    def countCommas(self, n):
        """
        :type n: int
        :rtype: int
        """
        ans=0
        step=1000
        while n>=step:
            ans+=(n-step+1)
            step*=1000
        return ans