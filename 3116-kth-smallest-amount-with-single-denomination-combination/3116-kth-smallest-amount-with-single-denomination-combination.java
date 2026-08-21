class Solution {
    public long findKthSmallest(int[] coins, int k) {
        Arrays.sort(coins);
        List<Integer> filtered = new ArrayList<>();
        for (int c : coins) {
            boolean isMultiple = false;
            for (int fc : filtered) {
                if (c % fc == 0) {
                    isMultiple = true;
                    break;
                }
            }
            if (!isMultiple) {
                filtered.add(c);
            }
        }

        int n = filtered.size();
        int numSubsets = (1 << n) - 1;
        long[] lcms = new long[numSubsets];
        int[] signs = new int[numSubsets];
        
        // Precompute LCM and PIE sign
        for (int i = 1; i <= numSubsets; i++) {
            long currentLcm = 1;
            int bits = 0;
            for (int j = 0; j < n; j++) {
                if ((i & (1 << j)) != 0) {
                    currentLcm = lcm(currentLcm, filtered.get(j));
                    bits++;
                }
            }
            lcms[i - 1] = currentLcm;
            signs[i - 1] = (bits % 2 == 1) ? 1 : -1;
        }

        // Binary Search
        long left = 1;
        long right = (long) filtered.get(0) * k;
        long ans = right;

        while (left <= right) {
            long mid = left + (right - left) / 2;
            long count = 0;
            
            for (int i = 0; i < numSubsets; i++) {
                count += signs[i] * (mid / lcms[i]);
            }
            
            if (count >= k) {
                ans = mid;
                right = mid - 1;
            } else {
                left = mid + 1;
            }
        }
        
        return ans;
    }

    private long gcd(long a, long b) {
        while (b != 0) {
            long temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    private long lcm(long a, long b) {
        return (a / gcd(a, b)) * b;
    }
}