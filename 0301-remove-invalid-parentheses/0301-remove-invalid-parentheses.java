class Solution {
    public List<String> removeInvalidParentheses(String s) {
        int remL = 0;
        int remR = 0;

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(') {
                remL++;
            } else if (c == ')') {
                if (remL > 0) {
                    remL--;
                } else {
                    remR++;
                }
            }
        }
        List<String> result = new ArrayList<>();
        dfs(s, 0, remL, remR, new StringBuilder(), result);
        return result;
    }

    private void dfs(String s, int index, int remL, int remR, StringBuilder sb, List<String> result) {
        if (remL == 0 && remR == 0) {
            String candidate = sb.toString() + s.substring(index);
            if (isValid(candidate)) {
                result.add(candidate);
            }
            return;
        }
        int originalLen = sb.length();
        for (int i = index; i < s.length(); i++) {
            if (i > index && s.charAt(i) == s.charAt(i - 1)) {
                sb.append(s.charAt(i));
                continue;
            }
            if (s.charAt(i) == '(' && remL > 0) {
                dfs(s, i + 1, remL - 1, remR, sb, result);
            } else if (s.charAt(i) == ')' && remR > 0) {
                dfs(s, i + 1, remL, remR - 1, sb, result);
            }
            sb.append(s.charAt(i));
        }
        sb.setLength(originalLen);
    }

    private boolean isValid(String str) {
        int balance = 0;
        for (int i = 0; i < str.length(); i++) {
            char c = str.charAt(i);
            if (c == '(') {
                balance++;
            } else if (c == ')') {
                balance--;
                if (balance < 0) return false;
            }
        }
        return balance == 0;
    }
}