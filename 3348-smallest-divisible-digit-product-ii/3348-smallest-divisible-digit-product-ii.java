class Solution {
    public String smallestNumber(String num, long t) {
        int t2 = 0, t3 = 0, t5 = 0, t7 = 0;
        long temp = t;
        while (temp % 2 == 0) { t2++; temp /= 2; }
        while (temp % 3 == 0) { t3++; temp /= 3; }
        while (temp % 5 == 0) { t5++; temp /= 5; }
        while (temp % 7 == 0) { t7++; temp /= 7; }
        if (temp > 1) return "-1";
        int[][] dp = new int[50][32];
        int[][] moves = {{1,0}, {0,1}, {2,0}, {1,1}, {3,0}, {0,2}};
        
        for (int i = 0; i < 50; i++) {
            for (int j = 0; j < 32; j++) {
                if (i == 0 && j == 0) continue;
                int best = 999999;
                for (int[] move : moves) {
                    int pi = Math.max(0, i - move[0]);
                    int pj = Math.max(0, j - move[1]);
                    if (pi == i && pj == j) continue;
                    best = Math.min(best, 1 + dp[pi][pj]);
                }
                dp[i][j] = best;
            }
        }
        
        int[][] pf = {
            {0,0,0,0}, {0,0,0,0}, {1,0,0,0}, {0,1,0,0},
            {2,0,0,0}, {0,0,1,0}, {1,1,0,0}, {0,0,0,1},
            {3,0,0,0}, {0,2,0,0}
        };
        
        int n = num.length();
        int[][] pref = new int[n + 1][4];
        pref[0] = new int[]{t2, t3, t5, t7};
        int zIdx = n;
        
        for (int i = 0; i < n; i++) {
            if (num.charAt(i) == '0') {
                zIdx = Math.min(zIdx, i);
                break;
            }
            int d = num.charAt(i) - '0';
            int[] prev = pref[i];
            pref[i + 1] = new int[]{
                Math.max(0, prev[0] - pf[d][0]),
                Math.max(0, prev[1] - pf[d][1]),
                Math.max(0, prev[2] - pf[d][2]),
                Math.max(0, prev[3] - pf[d][3])
            };
        }
        
        if (zIdx == n && pref[n][0] + pref[n][1] + pref[n][2] + pref[n][3] == 0) {
            return num;
        }
        
        int pivot = -1;
        int bestD = -1;
        
        for (int i = Math.min(n - 1, zIdx); i >= 0; i--) {
            int startD = (num.charAt(i) - '0') + 1;
            int[] prev = pref[i];
            
            for (int d = startD; d <= 9; d++) {
                int n0 = Math.max(0, prev[0] - pf[d][0]);
                int n1 = Math.max(0, prev[1] - pf[d][1]);
                int n2 = Math.max(0, prev[2] - pf[d][2]);
                int n3 = Math.max(0, prev[3] - pf[d][3]);
                int reqLen = n2 + n3 + dp[n0][n1];
                if (reqLen <= n - 1 - i) {
                    pivot = i;
                    bestD = d;
                    break;
                }
            }
            if (pivot != -1) break;
        }
        StringBuilder sb = new StringBuilder();
        if (pivot != -1) {
            sb.append(num.substring(0, pivot));
            sb.append(bestD);
            int[] curr = {
                Math.max(0, pref[pivot][0] - pf[bestD][0]),
                Math.max(0, pref[pivot][1] - pf[bestD][1]),
                Math.max(0, pref[pivot][2] - pf[bestD][2]),
                Math.max(0, pref[pivot][3] - pf[bestD][3])
            };
            for (int j = pivot + 1; j < n; j++) {
                for (int c = 1; c <= 9; c++) {
                    int n0 = Math.max(0, curr[0] - pf[c][0]);
                    int n1 = Math.max(0, curr[1] - pf[c][1]);
                    int n2 = Math.max(0, curr[2] - pf[c][2]);
                    int n3 = Math.max(0, curr[3] - pf[c][3]);
                    if (n2 + n3 + dp[n0][n1] <= n - 1 - j) {
                        sb.append(c);
                        curr = new int[]{n0, n1, n2, n3};
                        break;
                    }
                }
            }
        } else {
            int L = Math.max(n + 1, t5 + t7 + dp[t2][t3]);
            int[] curr = {t2, t3, t5, t7};
            for (int j = 0; j < L; j++) {
                for (int c = 1; c <= 9; c++) {
                    int n0 = Math.max(0, curr[0] - pf[c][0]);
                    int n1 = Math.max(0, curr[1] - pf[c][1]);
                    int n2 = Math.max(0, curr[2] - pf[c][2]);
                    int n3 = Math.max(0, curr[3] - pf[c][3]);
                    if (n2 + n3 + dp[n0][n1] <= L - 1 - j) {
                        sb.append(c);
                        curr = new int[]{n0, n1, n2, n3};
                        break;
                    }
                }
            }
        }
        return sb.toString();
    }
}