class Solution(object):
    def stoneGameIII(self, stoneValue):
        """
        :type stoneValue: List[int]
        :rtype: str
        """
        n=len(stoneValue)
        dp=[float('-inf')]*n+[0]
        for i in range(n-1,-1,-1):
            take_score=0
            for j in range(1,4):
                if i+j-1<n:
                    take_score+=stoneValue[i+j-1]
                    dp[i]=max(dp[i],take_score-dp[i+j])
        if dp[0]>0:
            return "Alice"
        elif dp[0]<0:
            return "Bob"
        else:
            return "Tie"