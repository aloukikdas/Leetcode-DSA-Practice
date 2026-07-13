class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        if dividend==-2**31 and divisor==-1:
            return 2**31-1
        negative=(dividend<0)!=(divisor<0)
        curr_dividend=abs(dividend)
        curr_divisor=abs(divisor)
        quotient=0
        while curr_dividend>=curr_divisor:
            temp_divisor=curr_divisor
            multiplier=1
            while curr_dividend>=(temp_divisor<<1):
                temp_divisor<<=1
                multiplier<<=1
            curr_dividend-=temp_divisor
            quotient+=multiplier
        if negative:
            quotient=-quotient
        return quotient
        
        