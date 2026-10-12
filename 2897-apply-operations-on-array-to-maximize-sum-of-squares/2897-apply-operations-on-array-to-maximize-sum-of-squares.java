import java.util.List;

class Solution {
    public int maxSum(List<Integer> nums, int k) {
        long MOD = 1_000_000_007L;
        int[] bitCount = new int[32];
        for (int num : nums) {
            for (int b = 0; b < 32; b++) {
                if (((num >> b) & 1) == 1) {
                    bitCount[b]++;
                }
            }
        }
        
        long totalSumOfSquares = 0;
        for (int i = 0; i < k; i++) {
            long currentNum = 0;
            for (int b = 0; b < 32; b++) {
                if (bitCount[b] > 0) {
                    currentNum |= (1L << b);
                    bitCount[b]--;
                }
            }
            long squared = (currentNum * currentNum) % MOD;
            totalSumOfSquares = (totalSumOfSquares + squared) % MOD;
        }
        
        return (int) totalSumOfSquares;
    }
}
