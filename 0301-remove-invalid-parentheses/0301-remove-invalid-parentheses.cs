public class Solution {
    public IList<string> RemoveInvalidParentheses(string s) {
        int remL = 0;
        int remR = 0;
        foreach (char c in s) {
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
        List<string> result = new List<string>();
        Dfs(s, 0, remL, remR, new StringBuilder(), result);
        return result;
    }
    private void Dfs(string s, int index, int remL, int remR, StringBuilder sb, List<string> result) {
        if (remL == 0 && remR == 0) {
            string candidate = sb.ToString() + s.Substring(index);
            if (IsValid(candidate)) {
                result.Add(candidate);
            }
            return;
        }
        int originalLen = sb.Length;
        for (int i = index; i < s.Length; i++) {
            if (i > index && s[i] == s[i - 1]) {
                sb.Append(s[i]);
                continue;
            }
            if (s[i] == '(' && remL > 0) {
                Dfs(s, i + 1, remL - 1, remR, sb, result);
            } else if (s[i] == ')' && remR > 0) {
                Dfs(s, i + 1, remL, remR - 1, sb, result);
            }
            sb.Append(s[i]);
        }
        sb.Length = originalLen;
    }
    private bool IsValid(string str) {
        int balance = 0;
        foreach (char c in str) {
            if (c == '(') balance++;
            else if (c == ')') {
                balance--;
                if (balance < 0) return false;
            }
        }
        return balance == 0;
    }
}