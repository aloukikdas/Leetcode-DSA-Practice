class Solution(object):
    def sumAndMultiply(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n==0:
            return 0
        s=str(n)
        st=""
        sum=0
        for i in s:
            if i!="0":
                st+=i
                sum+=int(i)
        x=int(st)
        return x*sum
