class Solution {
    public boolean isInterleave(String s1, String s2, String s3) {
        if (s1.length() + s2.length() != s3.length()) {
            return false;
        }
        if (s1.length() < s2.length()) {
            String temp = s1;
            s1 = s2;
            s2 = temp;
        }
        int cols = s2.length();
        boolean[] dp = new boolean[cols + 1];
        dp[0] = true;
        for (int j = 1; j <= cols; j++) {
            dp[j] = dp[j - 1] && s2.charAt(j - 1) == s3.charAt(j - 1);
        }
        for (int i = 1; i <= s1.length(); i++) {
            dp[0] = dp[0] && s1.charAt(i - 1) == s3.charAt(i - 1);
            for (int j = 1; j <= cols; j++) {
                boolean matchS1 = dp[j] && s1.charAt(i - 1) == s3.charAt(i + j - 1);
                boolean matchS2 = dp[j - 1] && s2.charAt(j - 1) == s3.charAt(i + j - 1);
                dp[j] = matchS1 || matchS2;
            }
        }
        return dp[cols];
    }
}