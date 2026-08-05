class Solution {
    public String minWindow(String s, String t) {
        if (s==null || s.length()==0 || t==null || t.length()==0) {
            return "";
        }
        int[] needed = new int[128];
        for (char c : t.toCharArray()) {
            needed[c]++;
        }
        int left = 0;
        int right = 0;
        int required = t.length();
        int minLen = Integer.MAX_VALUE;
        int startIdx = 0;
        while (right < s.length()) {
            char charRight = s.charAt(right);
            if (needed[charRight] > 0) {
                required--;
            }
            needed[charRight]--;
            right++;
            while (required == 0) {
                if (right - left < minLen) {
                    minLen = right - left;
                    startIdx = left;
                }
                char charLeft = s.charAt(left);
                needed[charLeft]++;
                if (needed[charLeft] > 0) {
                    required++;
                }
                left++;
            }
        }
        return minLen==Integer.MAX_VALUE?"":s.substring(startIdx,startIdx+minLen);
    }
}