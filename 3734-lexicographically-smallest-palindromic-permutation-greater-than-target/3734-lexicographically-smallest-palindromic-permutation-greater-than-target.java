class Solution {
    public String lexPalindromicPermutation(String s, String target) {
        int n = s.length();
        int[] freq = new int[26];
        for (char c : s.toCharArray()) {
            freq[c - 'a']++;
        }
        int oddCount = 0;
        String midChar = "";
        int[] halfFreq = new int[26];
        for (int i = 0; i < 26; i++) {
            if (freq[i] % 2 != 0) {
                oddCount++;
                midChar = String.valueOf((char) (i + 'a'));
            }
            halfFreq[i] = freq[i] / 2;
        }
        if (oddCount > 1) {
            return "";
        }
        int M = n / 2;
        int maxP = 0;
        int[] tempFreq = halfFreq.clone();
        for (int i = 0; i < M; i++) {
            int cIdx = target.charAt(i) - 'a';
            if (tempFreq[cIdx] > 0) {
                tempFreq[cIdx]--;
                maxP++;
            } else {
                break;
            }
        }
        if (maxP == M) {
            String leftHalf = target.substring(0, M);
            String rightHalf = new StringBuilder(leftHalf).reverse().toString();
            String pal = leftHalf + midChar + rightHalf;
            if (pal.compareTo(target) > 0) {
                return pal;
            }
        }
        int startP = Math.min(maxP, M - 1);
        for (int p = startP; p >= 0; p--) {
            int targetIdx = target.charAt(p) - 'a';
            int[] avail = halfFreq.clone();
            for (int i = 0; i < p; i++) {
                avail[target.charAt(i) - 'a']--;
            }
            int chosenIdx = -1;
            for (int i = targetIdx + 1; i < 26; i++) {
                if (avail[i] > 0) {
                    chosenIdx = i;
                    break;
                }
            }
            if (chosenIdx != -1) {
                avail[chosenIdx]--;
                StringBuilder leftHalf = new StringBuilder();
                leftHalf.append(target.substring(0, p));
                leftHalf.append((char) (chosenIdx + 'a'));
                for (int i = 0; i < 26; i++) {
                    while (avail[i] > 0) {
                        leftHalf.append((char) (i + 'a'));
                        avail[i]--;
                    }
                }
                String left = leftHalf.toString();
                String right = leftHalf.reverse().toString();
                return left + midChar + right;
            }
        }
        return "";
    }
}