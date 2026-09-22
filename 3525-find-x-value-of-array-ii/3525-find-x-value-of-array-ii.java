class Solution {
    int[] tree_prod;
    int[][] tree_count;
    int ans;
    int acc_prod;
    int K;

    public int[] resultArray(int[] nums, int k, int[][] queries) {
        int n = nums.length;
        this.K = k;
        tree_prod = new int[4 * n];
        tree_count = new int[4 * n][k];

        build(1, 0, n - 1, nums);

        int m = queries.length;
        int[] result = new int[m];

        for (int i = 0; i < m; i++) {
            int idx = queries[i][0];
            int val = queries[i][1];
            int start = queries[i][2];
            int x = queries[i][3];

            update(1, 0, n - 1, idx, val);

            ans = 0;
            acc_prod = 1;
            query(1, 0, n - 1, start, n - 1, x);
            result[i] = ans;
        }

        return result;
    }

    void build(int node, int L, int R, int[] nums) {
        if (L == R) {
            int v = nums[L] % K;
            tree_prod[node] = v;
            tree_count[node][v] = 1;
            return;
        }
        int mid = L + (R - L) / 2;
        build(2 * node, L, mid, nums);
        build(2 * node + 1, mid + 1, R, nums);
        merge(node);
    }

    void update(int node, int L, int R, int idx, int val) {
        if (L == R) {
            int v = val % K;
            tree_prod[node] = v;
            for (int i = 0; i < K; i++) {
                tree_count[node][i] = 0;
            }
            tree_count[node][v] = 1;
            return;
        }
        int mid = L + (R - L) / 2;
        if (idx <= mid) {
            update(2 * node, L, mid, idx, val);
        } else {
            update(2 * node + 1, mid + 1, R, idx, val);
        }
        merge(node);
    }

    void merge(int node) {
        int left = 2 * node;
        int right = 2 * node + 1;
        tree_prod[node] = (tree_prod[left] * tree_prod[right]) % K;

        for (int i = 0; i < K; i++) {
            tree_count[node][i] = tree_count[left][i];
        }

        for (int i = 0; i < K; i++) {
            if (tree_count[right][i] > 0) {
                int combined = (tree_prod[left] * i) % K;
                tree_count[node][combined] += tree_count[right][i];
            }
        }
    }

    void query(int node, int L, int R, int qL, int qR, int target_x) {
        if (qL <= L && R <= qR) {
            for (int i = 0; i < K; i++) {
                if ((acc_prod * i) % K == target_x) {
                    ans += tree_count[node][i];
                }
            }
            acc_prod = (acc_prod * tree_prod[node]) % K;
            return;
        }
        int mid = L + (R - L) / 2;
        if (qL <= mid) {
            query(2 * node, L, mid, qL, qR, target_x);
        }
        if (qR > mid) {
            query(2 * node + 1, mid + 1, R, qL, qR, target_x);
        }
    }
}