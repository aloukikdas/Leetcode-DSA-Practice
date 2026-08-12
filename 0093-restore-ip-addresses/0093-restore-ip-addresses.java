import java.util.ArrayList;
import java.util.List;

class Solution {
    public List<String> restoreIpAddresses(String s) {
        List<String> res = new ArrayList<>();
        if (s == null || s.length() < 4 || s.length() > 12) {
            return res;
        }
        backtrack(s, 0, new ArrayList<>(), res);
        return res;
    }
    private void backtrack(String s, int start, List<String> current, List<String> res) {
        if (current.size() == 4) {
            if (start == s.length()) {
                res.add(String.join(".", current));
            }
            return;
        }
        for (int len = 1; len <= 3; len++) {
            if (start + len > s.length()) {
                break;
            }
            String part = s.substring(start, start + len);
            if (part.length() > 1 && part.startsWith("0")) {
                continue;
            }
            if (Integer.parseInt(part) > 255) {
                continue;
            }
            current.add(part);
            backtrack(s, start + len, current, res);
            current.remove(current.size() - 1);
        }
    }
}