class Solution {
    public String stoneGameIII(int[] stoneValue) {
        int n=stoneValue.length;
        int[] dp=new int[n+1];
        for (int i=0;i<n;i++){
            dp[i]=Integer.MIN_VALUE;
        }
        dp[n]=0;
        for (int i=n-1;i>=0;i--){
            int take_score=0;
            for (int j=1;j<=3;j++){
                if (i+j-1<n){
                    take_score+=stoneValue[i+j-1];
                    dp[i]=Math.max(dp[i],take_score-dp[i+j]);
                }
            }
        }
        if (dp[0]>0){return "Alice";}
        else if (dp[0]<0){return "Bob";}
        else{return "Tie";}
    }
}