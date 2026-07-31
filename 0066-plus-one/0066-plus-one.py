class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        """
        d=[]
        s=""
        for i in digits:
            s+=str(i)
        n=int(s)+1
        s=str(n)
        for i in s:
            d.append(int(i))
        return d
        """
        n=len(digits)
        for i in range(n-1,-1,-1):
            if digits[i]<9:
                digits[i]+=1
                return digits
            digits[i]=0
        return [1]+digits