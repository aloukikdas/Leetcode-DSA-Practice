class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        MAX_INT=2**31-1
        sign= -1 if x<0 else 1
        x=abs(x)
        res=0
        while x!=0:
            pop=x%10
            x//=10
            if res>MAX_INT//10 or (res==MAX_INT//10 and pop>7):
                return 0
            res=(res*10)+pop
        return res*sign