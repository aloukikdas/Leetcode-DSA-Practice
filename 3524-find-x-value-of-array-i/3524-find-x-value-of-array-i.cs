public class Solution {
    public long[] ResultArray(int[] nums, int k) {
        long[] res = new long[k];
        long[] count = new long[k];
        foreach (int num in nums) {
            int val = num % k;
            long[] nextCount = new long[k];
            nextCount[val]++;
            for (int r = 0; r < k; r++) {
                if (count[r] > 0) {
                    int newRem = (int)((1L * r * val) % k);
                    nextCount[newRem] += count[r];
                }
            }
            for (int r = 0; r < k; r++) {
                res[r] += nextCount[r];
            }
            count = nextCount;
        }
        return res;
    }
}