class Solution {
    public int[] validSequence(String word1, String word2) {
        int n = word1.length();
        int m = word2.length();
        int[] suf = new int[n + 1];
        int p2 = m - 1;
        for (int j = n - 1; j >= 0; j--) {
            if (p2 >= 0 && word1.charAt(j) == word2.charAt(p2)) {
                suf[j] = suf[j + 1] + 1;
                p2--;
            } else {
                suf[j] = suf[j + 1];
            }
        }
        int[] seq = new int[m];
        int i = 0;
        boolean skipped = false;
        for (int j = 0; j < n; j++) {
            if (i == m) {
                break;
            }
            if (word1.charAt(j) == word2.charAt(i)) {
                seq[i] = j;
                i++;
            } else if (!skipped && suf[j + 1] >= m - 1 - i) {
                seq[i] = j;
                i++;
                skipped = true;
            }
        }
        if (i == m) {
            return seq;
        }
        return new int[0];
    }
}