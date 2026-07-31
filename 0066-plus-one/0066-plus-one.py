class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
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