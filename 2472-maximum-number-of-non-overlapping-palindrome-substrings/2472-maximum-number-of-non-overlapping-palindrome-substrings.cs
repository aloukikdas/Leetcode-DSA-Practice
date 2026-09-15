public class Solution {
    public int MaxPalindromes(string s, int k) {
        int n=s.Length;
        int[] dp=new int[n+1];
        for (int i=1;i<=n;i++){
            dp[i]=dp[i-1];
            if (i>=k && isPalindrome(s,i-k,i-1)){
                dp[i]=Math.Max(dp[i],dp[i-k]+1);
            }
            if (i>=k+1 && isPalindrome(s,i-k-1,i-1)){
                dp[i]=Math.Max(dp[i],dp[i-k-1]+1);
            }
        }
        return dp[n];
    }
    private bool isPalindrome(string s,int l,int r){
        while (l<r){
            if (s[l]!=s[r]){
                return false;
            }
            l++;
            r--;
        }
        return true;
    }
}