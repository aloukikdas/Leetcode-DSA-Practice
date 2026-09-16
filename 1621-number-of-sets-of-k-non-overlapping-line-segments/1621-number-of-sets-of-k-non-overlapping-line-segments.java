public class Solution {
    private static final int MOD = 1000000007;
    public int numberOfSets(int n, int k) {
        int totalN = n + k - 1;
        int r = 2 * k;
        if (r > totalN) return 0;
        if (r > totalN - r) r = totalN - r;
        long numerator = 1;
        long denominator = 1;
        for (int i = 1; i <= r; i++) {
            numerator = (numerator * (totalN - i + 1)) % MOD;
            denominator = (denominator * i) % MOD;
        }
        return (int)((numerator * ModInverse(denominator, MOD - 2)) % MOD);
    }
    private long ModInverse(long baseVal, long exp) {
        long res = 1;
        baseVal %= MOD;
        while (exp > 0) {
            if ((exp & 1) == 1) res = (res * baseVal) % MOD;
            baseVal = (baseVal * baseVal) % MOD;
            exp >>= 1;
        }
        return res;
    }
}