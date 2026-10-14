class Solution(object):
    def maxSumOfSquares(self, num, sum):
        """
        :type num: int
        :type sum: int
        :rtype: str
        """
        if sum>9 * num:
            return ""
        nines=sum//9
        rem=sum%9
        ans=["9"]*nines
        if rem>0:
            ans.append(str(rem))
        zeros=num-len(ans)
        ans.extend(["0"]*zeros)
        return "".join(ans)