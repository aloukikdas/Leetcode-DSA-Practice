import java.util.Arrays;

class Solution {
    int[][] memo;
    int[] prefix;
    
    public int stoneGameV(int[] stoneValue) {
        int n = stoneValue.length;
        memo = new int[n][n];
        prefix = new int[n + 1];
        
        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + stoneValue[i];
            Arrays.fill(memo[i], -1);
        }
        return dp(0, n - 1);
    }
    private int dp(int left, int right) {
        if (left == right) {
            return 0;
        }
        if (memo[left][right] != -1) {
            return memo[left][right];
        }
        int maxScore = 0;
        for (int i = left; i < right; i++) {
            int leftSum = prefix[i + 1] - prefix[left];
            int rightSum = prefix[right + 1] - prefix[i + 1];
            if (leftSum < rightSum) {
                maxScore = Math.max(maxScore, leftSum + dp(left, i));
            } else if (leftSum > rightSum) {
                maxScore = Math.max(maxScore, rightSum + dp(i + 1, right));
            } else {
                maxScore = Math.max(maxScore, leftSum + Math.max(dp(left, i), dp(i + 1, right)));
            }
        }
        memo[left][right] = maxScore;
        return maxScore;
    }
}