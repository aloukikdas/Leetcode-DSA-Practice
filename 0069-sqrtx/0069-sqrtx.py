class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        l=1
        r=x//2
        ans=0
        while l<=r:
            mid=l+(r-l)//2
            sq=mid*mid
            if sq==x:
                return mid
            elif sq<x:
                ans=mid
                l=mid+1
            else:
                r=mid-1
        return ans