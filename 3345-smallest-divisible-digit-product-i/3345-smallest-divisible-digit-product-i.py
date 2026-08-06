class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        while True:
            n1=n
            p=1
            while n1>0:
                p*=n1%10
                n1//=10
            if p%t==0:
                return n
            n+=1