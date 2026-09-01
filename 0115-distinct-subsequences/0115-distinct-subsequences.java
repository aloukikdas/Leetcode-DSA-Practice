class Solution {
    public int numDistinct(String s, String t) {
        int T=t.length();
        int S=s.length();
        if (T>S){return 0;}
        int[] dp=new int[T+1];
        dp[0]=1;
        for (int i=1;i<=S;i++){
            char c=s.charAt(i-1);
            for (int j=T;j>=1;j--){
                if (c==t.charAt(j-1)){
                    dp[j]=dp[j]+dp[j-1];
                }
            }
        }
        return dp[T];
    }
}