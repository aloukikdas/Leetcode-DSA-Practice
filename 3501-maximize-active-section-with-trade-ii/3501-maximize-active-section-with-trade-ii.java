import java.util.ArrayList;
import java.util.List;

class Solution {
    class MaxSegTree {
        int n;
        int[] tree;
        public MaxSegTree(int[] data) {
            n = data.length;
            if (n == 0) return;
            tree = new int[2 * n];
            for (int i = 0; i < n; i++) tree[n + i] = data[i];
            for (int i = n - 1; i > 0; i--) tree[i] = Math.max(tree[i << 1], tree[i << 1 | 1]);
        }
        public int query(int l, int r) {
            if (l > r) return 0;
            l += n; r += n + 1;
            int res = 0;
            while (l < r) {
                if ((l & 1) == 1) res = Math.max(res, tree[l++]);
                if ((r & 1) == 1) res = Math.max(res, tree[--r]);
                l >>= 1; r >>= 1;
            }
            return res;
        }
    }
    class MinSegTree {
        int n;
        int[] tree;
        public MinSegTree(int[] data) {
            n = data.length;
            if (n == 0) return;
            tree = new int[2 * n];
            for (int i = 0; i < n; i++) tree[n + i] = data[i];
            for (int i = n - 1; i > 0; i--) tree[i] = Math.min(tree[i << 1], tree[i << 1 | 1]);
        }
        public int query(int l, int r) {
            if (l > r) return Integer.MAX_VALUE;
            l += n; r += n + 1;
            int res = Integer.MAX_VALUE;
            while (l < r) {
                if ((l & 1) == 1) res = Math.min(res, tree[l++]);
                if ((r & 1) == 1) res = Math.min(res, tree[--r]);
                l >>= 1; r >>= 1;
            }
            return res;
        }
    }
    private int bisectLeft(int[] arr, int target) {
        int low = 0, high = arr.length;
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] < target) low = mid + 1;
            else high = mid;
        }
        return low;
    }
    private int bisectRight(int[] arr, int target) {
        int low = 0, high = arr.length;
        while (low < high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] <= target) low = mid + 1;
            else high = mid;
        }
        return low;
    }
    public List<Integer> maxActiveSectionsAfterTrade(String s, int[][] queries) {
        int n = s.length();
        int totalSOnes = 0;
        char[] sArr = s.toCharArray();
        for (char c : sArr) {
            if (c == '1') totalSOnes++;
        }
        List<Integer> startsList = new ArrayList<>();
        List<Integer> endsList = new ArrayList<>();
        List<Integer> lensList = new ArrayList<>();
        int i = 0;
        while (i < n) {
            if (sArr[i] == '0') {
                int start = i;
                while (i < n && sArr[i] == '0') i++;
                startsList.add(start);
                endsList.add(i - 1);
                lensList.add(i - start);
            } else {
                i++;
            }
        }
        int K = startsList.size();
        int[] Z_starts = new int[K];
        int[] Z_ends = new int[K];
        int[] Z_lens = new int[K];
        for (int j = 0; j < K; j++) {
            Z_starts[j] = startsList.get(j);
            Z_ends[j] = endsList.get(j);
            Z_lens[j] = lensList.get(j);
        }
        int[] O = new int[K];
        for (int j = 1; j < K; j++) {
            O[j] = Z_starts[j] - Z_ends[j - 1] - 1;
        }
        int[] S = new int[Math.max(0, K - 1)];
        for (int j = 0; j < K - 1; j++) {
            S[j] = Z_lens[j] + Z_lens[j + 1];
        }
        MaxSegTree maxZTree = new MaxSegTree(Z_lens);
        MinSegTree minOTree = new MinSegTree(O);
        MaxSegTree maxSumTree = new MaxSegTree(S);
        List<Integer> ans = new ArrayList<>();
        for (int q = 0; q < queries.length; q++) {
            int L = queries[q][0];
            int R = queries[q][1];
            int A = bisectLeft(Z_ends, L);
            int B = bisectRight(Z_starts, R) - 1;
            if (A >= B) {
                ans.add(totalSOnes);
                continue;
            }
            int zA = Math.min(R, Z_ends[A]) - Math.max(L, Z_starts[A]) + 1;
            int zB = Math.min(R, Z_ends[B]) - Math.max(L, Z_starts[B]) + 1;
            int maxMerged = 0;
            if (A + 1 == B) {
                maxMerged = zA + zB;
            } else {
                int val1 = zA + Z_lens[A + 1];
                int val2 = Z_lens[B - 1] + zB;
                int val3 = 0;
                if (B - A >= 3) {
                    val3 = maxSumTree.query(A + 1, B - 2);
                }
                maxMerged = Math.max(val1, Math.max(val2, val3));
            }
            int minO = minOTree.query(A + 1, B);
            int maxZ = Math.max(zA, zB);
            if (B - A >= 2) {
                int midZ = maxZTree.query(A + 1, B - 1);
                maxZ = Math.max(maxZ, midZ);
            }
            int maxIndep = maxZ - minO;
            int maxGain = Math.max(maxMerged, maxIndep);
            ans.add(totalSOnes + maxGain);
        }
        return ans;
    }
}