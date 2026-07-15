class Solution(object):
    def gcdOfOddEvenSums(self, n):
        """
        :type n: int
        :rtype: int
        """
        evensum=0
        oddsum=0
        for i in range(1,2*n+1):
            if i%2==0:
                evensum+=i
            else:
                oddsum+=i
        return self.gcd(oddsum,evensum)
    def gcd(self,a,b):
        while b!=0:
            a,b=b,a%b
        return abs(a)