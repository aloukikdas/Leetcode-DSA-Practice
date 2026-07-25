class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        nums=[]
        for num in str(n):
            nums.append(int(num))
        nums.sort()
        prd=nums[-1]*nums[-2]
        return prd