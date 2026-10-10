class Solution {
    public long minSumSquareDiff(int[] nums1, int[] nums2, int k1, int k2) {
        int n = nums1.length;
        long k = (long) k1 + k2;
        
        int maxDiff = 0;
        int[] diffs = new int[n];
        for (int i = 0; i < n; i++) {
            int d = Math.abs(nums1[i] - nums2[i]);
            diffs[i] = d;
            if (d > maxDiff) {
                maxDiff = d;
            }
        }
        
        if (maxDiff == 0) {
            return 0L;
        }
        
        int[] count = new int[maxDiff + 1];
        for (int d : diffs) {
            count[d]++;
        }
        
        for (int d = maxDiff; d > 0; d--) {
            if (count[d] == 0) continue;
            
            if (k >= count[d]) {
                k -= count[d];
                count[d - 1] += count[d];
                count[d] = 0;
            } else {
                count[d - 1] += (int) k;
                count[d] -= (int) k;
                k = 0;
                break;
            }
        }
        
        long result = 0L;
        for (int d = 1; d <= maxDiff; d++) {
            if (count[d] > 0) {
                result += (long) count[d] * (long) d * (long) d;
            }
        }
        
        return result;
    }
}