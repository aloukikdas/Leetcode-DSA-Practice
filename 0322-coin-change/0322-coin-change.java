class Solution {
    public int coinChange(int[] coins, int amount) {
        int max_val=amount+1;
        int[] dp=new int[max_val];
        Arrays.fill(dp,max_val);
        dp[0]=0;
        for (int i=1;i<=amount;i++){
            for (int c:coins){
                if ((i-c)>=0){
                    dp[i]=Math.min(dp[i],dp[i-c]+1);
                }
            }
        }
        return dp[amount]>amount? -1: dp[amount];
    }
}