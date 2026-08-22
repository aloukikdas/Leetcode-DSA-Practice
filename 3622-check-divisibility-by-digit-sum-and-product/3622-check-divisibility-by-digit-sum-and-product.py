class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """
        """
        num=[]
        sum=0
        prd=1
        for i in str(n):
            num.append(int(i))
        for i in num:
            sum+=i
            prd*=i
        if n%(sum+prd)!=0:
            return False
        return True"""
        sum=0
        prd=1
        temp=n
        while temp>0:
            d=temp%10
            sum+=d
            prd*=d
            temp//=10
        if n%(sum+prd)==0:
            return True
        else:
            return False