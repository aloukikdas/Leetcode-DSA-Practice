class Solution {
    public int stoneGameVIII(int[] stones) {
        int n = stones.length;
        int[] prefix = new int[n];
        
        prefix[0] = stones[0];
        for (int i = 1; i < n; i++) {
            prefix[i] = prefix[i - 1] + stones[i];
        }
        
        // The ultimate last move: taking everything left on the board.
        // We track the maximum score difference a player can secure from this point onward.
        int bestDiff = prefix[n - 1];
        
        // Evaluate every possible move from right to left
        // We cannot choose index 0, because x > 1
        for (int i = n - 2; i >= 1; i--) {
            int takeNow = prefix[i] - bestDiff;
            
            // Overwrite our best difference if playing on this turn yields a better result
            if (takeNow > bestDiff) {
                bestDiff = takeNow;
            }
        }
        
        return bestDiff;
    }
}