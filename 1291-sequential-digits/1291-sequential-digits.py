class Solution(object):
    def sequentialDigits(self, low, high):
        """
        :type low: int
        :type high: int
        :rtype: List[int]
        """
        ans=[]
        master="123456789"
        Max=len(str(high))
        Min=len(str(low))
        for length in range(Min,Max+1):
            for start in range(10-length):
                num=int(master[start:start+length])
                if low<=num<=high:
                    ans.append(num)
        return ans
