import math
class Solution(object):
    def gcd(self,a,b):
        while b!=0:
            a,b=b,a%b
        return abs(a)
    def subsequencePairCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        MOD=10**9+7
        max_val=max(nums)
        dp=[[0]*(max_val+1) for _ in range(max_val+1)]
        dp[0][0]=1
        for num in nums:
            next_dp=[row[:] for row in dp]
            for g1 in range(max_val+1):
                for g2 in range(max_val+1):
                    if dp[g1][g2]>0:
                        new_g1=num if g1==0 else self.gcd(g1,num)
                        next_dp[new_g1][g2]=(next_dp[new_g1][g2]+dp[g1][g2])%MOD
                        new_g2=num if g2==0 else self.gcd(g2,num)
                        next_dp[g1][new_g2]=(next_dp[g1][new_g2]+dp[g1][g2])%MOD
            dp=next_dp
        ans=0
        for i in range(1,max_val+1):
            ans=(ans+dp[i][i])%MOD
        return ans