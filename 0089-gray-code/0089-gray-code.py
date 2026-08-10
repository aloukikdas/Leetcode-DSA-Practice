class Solution(object):
    def grayCode(self, n):
        """
        :type n: int
        :rtype: List[int]
        """
        result=[0]
        for i in range(n):
            adder=1<<i
            for j in range(len(result)-1,-1,-1):
                result.append(result[j]+adder)
        return result