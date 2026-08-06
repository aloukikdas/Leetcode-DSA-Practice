class Solution(object):
    def smallestNumber(self, n, t):
        """
        :type n: int
        :type t: int
        :rtype: int
        """
        while True:
            n1=n
            prd=1
            while n1>0:
                digit=n1%10
                prd*=digit
                n1//=10
            if prd%t==0:
                return n
            else:
                n+=1
