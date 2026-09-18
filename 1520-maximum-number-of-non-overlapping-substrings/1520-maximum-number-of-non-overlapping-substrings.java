import java.util.*;

class Solution {
    public List<String> maxNumOfSubstrings(String s) {
        int[] first = new int[26];
        int[] last = new int[26];
        Arrays.fill(first, -1);
        int n = s.length();
        for (int i = 0; i < n; i++) {
            int c = s.charAt(i) - 'a';
            if (first[c] == -1) {
                first[c] = i;
            }
            last[c] = i;
        }
        List<int[]> intervals = new ArrayList<>();
        for (int i = 0; i < 26; i++) {
            if (first[i] == -1) continue;
            int start = first[i];
            int end = last[i];
            boolean isValid = true;
            for (int j = start; j <= end; j++) {
                int currChar = s.charAt(j) - 'a';
                if (first[currChar] < start) {
                    isValid = false;
                    break;
                }
                end = Math.max(end, last[currChar]);
            }   
            if (isValid) {
                intervals.add(new int[]{end, start});
            }
        }
        intervals.sort((a, b) -> Integer.compare(a[0], b[0]));
        List<String> res = new ArrayList<>();
        int prevEnd = -1;
        for (int[] interval : intervals) {
            int end = interval[0];
            int start = interval[1];
            if (start > prevEnd) {
                res.add(s.substring(start, end + 1));
                prevEnd = end;
            }
        }
        return res;
    }
}