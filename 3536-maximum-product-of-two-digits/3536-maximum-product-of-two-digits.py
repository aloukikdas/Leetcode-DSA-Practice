class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        """
        nums=[]
        for num in str(n):
            nums.append(int(num))
        nums.sort()
        prd=nums[-1]*nums[-2]
        return prd
        """
        """
        firstmax=0
        secondmax=0
        while n>0:
            digit=n%10
            n//=10
            if digit>firstmax:
                secondmax=firstmax
                firstmax=digit
            elif digit>secondmax:
                secondmax=digit
        return firstmax*secondmax
        """
        m=sorted(str(n))
        return int(m[-1])*int(m[-2])