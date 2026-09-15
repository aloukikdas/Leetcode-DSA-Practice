class Solution(object):
    def maxPalindromes(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        dp = [0] * (n + 1)
        
        for i in range(1, n + 1):
            dp[i] = dp[i - 1]
            if i >= k:
                sub_k = s[i - k : i]
                if sub_k == sub_k[::-1]:
                    if dp[i - k] + 1 > dp[i]:
                        dp[i] = dp[i - k] + 1
            if i >= k + 1:
                sub_k1 = s[i - k - 1 : i]
                if sub_k1 == sub_k1[::-1]:
                    if dp[i - k - 1] + 1 > dp[i]:
                        dp[i] = dp[i - k - 1] + 1  
        return dp[n]