class Solution {
    public int stoneGameII(int[] piles) {
        int n = piles.length;
        int[] suffix = new int[n];
        suffix[n - 1] = piles[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            suffix[i] = suffix[i + 1] + piles[i];
        }
        int[][] memo = new int[n][n + 1];
        
        return play(0, 1, piles, suffix, memo);
    }
    private int play(int idx, int m, int[] piles, int[] suffix, int[][] memo) {
        int n = piles.length;
        if (idx + 2 * m >= n) {
            return suffix[idx];
        }
        if (memo[idx][m] != 0) {
            return memo[idx][m];
        }
        int bestScore = 0;
        for (int x = 1; x <= 2 * m; x++) {
            int nextM = Math.max(m, x);
            int opponentBest = play(idx + x, nextM, piles, suffix, memo);
            int myScore = suffix[idx] - opponentBest;
            if (myScore > bestScore) {
                bestScore = myScore;
            }
        }
        memo[idx][m] = bestScore;
        return bestScore;
    }
}