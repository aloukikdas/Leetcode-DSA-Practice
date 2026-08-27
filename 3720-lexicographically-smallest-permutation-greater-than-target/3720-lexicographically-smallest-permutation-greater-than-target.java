class Solution {
    public String lexGreaterPermutation(String s, String target) {
        int n = s.length();
        int[] freq = new int[26];
        for (char c : s.toCharArray()) {
            freq[c - 'a']++;
        }
        int maxP = 0;
        for (int i = 0; i < n; i++) {
            int idx = target.charAt(i) - 'a';
            if (freq[idx] > 0) {
                freq[idx]--;
                maxP++;
            } else {
                break;
            }
        }
        if (maxP == n) {
            maxP--;
            freq[target.charAt(maxP) - 'a']++;
        }
        for (int p = maxP; p >= 0; p--) {
            int targetCharIdx = target.charAt(p) - 'a';
            int chosenCharIdx = -1;
            for (int i = targetCharIdx + 1; i < 26; i++) {
                if (freq[i] > 0) {
                    chosenCharIdx = i;
                    break;
                }
            }
            if (chosenCharIdx != -1) {
                freq[chosenCharIdx]--;
                StringBuilder sb = new StringBuilder();
                sb.append(target.substring(0, p));
                sb.append((char) (chosenCharIdx + 'a'));
                for (int i = 0; i < 26; i++) {
                    while (freq[i] > 0) {
                        sb.append((char) (i + 'a'));
                        freq[i]--;
                    }
                }
                return sb.toString();
            }
            if (p > 0) {
                freq[target.charAt(p - 1) - 'a']++;
            }
        }
        return "";
    }
}