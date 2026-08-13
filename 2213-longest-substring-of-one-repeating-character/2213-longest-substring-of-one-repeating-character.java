class Solution {
    int[] treeMax;
    int[] treePref;
    int[] treeSuff;
    char[] treePrefC;
    char[] treeSuffC;
    int[] treeSize;

    public int[] longestRepeating(String s, String queryCharacters, int[] queryIndices) {
        int n = s.length();
        treeMax = new int[4 * n];
        treePref = new int[4 * n];
        treeSuff = new int[4 * n];
        treePrefC = new char[4 * n];
        treeSuffC = new char[4 * n];
        treeSize = new int[4 * n];
        build(1, 0, n - 1, s);
        int k = queryIndices.length;
        int[] ans = new int[k];
        for (int i = 0; i < k; i++) {
            update(1, 0, n - 1, queryIndices[i], queryCharacters.charAt(i));
            ans[i] = treeMax[1];
        }
        return ans;
    }
    private void pushUp(int node) {
        int left = 2 * node;
        int right = 2 * node + 1;
        treeSize[node] = treeSize[left] + treeSize[right];
        treePrefC[node] = treePrefC[left];
        treeSuffC[node] = treeSuffC[right];
        treePref[node] = treePref[left];
        if (treePref[left] == treeSize[left] && treeSuffC[left] == treePrefC[right]) {
            treePref[node] += treePref[right];
        }
        treeSuff[node] = treeSuff[right];
        if (treeSuff[right] == treeSize[right] && treeSuffC[left] == treePrefC[right]) {
            treeSuff[node] += treeSuff[left];
        }
        treeMax[node] = Math.max(treeMax[left], treeMax[right]);
        if (treeSuffC[left] == treePrefC[right]) {
            treeMax[node] = Math.max(treeMax[node], treeSuff[left] + treePref[right]);
        }
    }
    private void build(int node, int start, int end, String s) {
        if (start == end) {
            treeMax[node] = 1;
            treePref[node] = 1;
            treeSuff[node] = 1;
            treePrefC[node] = s.charAt(start);
            treeSuffC[node] = s.charAt(start);
            treeSize[node] = 1;
            return;
        }
        int mid = start + (end - start) / 2;
        build(2 * node, start, mid, s);
        build(2 * node + 1, mid + 1, end, s);
        pushUp(node);
    }
    private void update(int node, int start, int end, int idx, char val) {
        if (start == end) {
            treePrefC[node] = val;
            treeSuffC[node] = val;
            return;
        }
        int mid = start + (end - start) / 2;
        if (idx <= mid) {
            update(2 * node, start, mid, idx, val);
        } else {
            update(2 * node + 1, mid + 1, end, idx, val);
        }
        pushUp(node);
    }
}