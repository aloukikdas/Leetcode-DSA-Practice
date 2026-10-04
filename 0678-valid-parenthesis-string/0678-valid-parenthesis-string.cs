public class Solution {
    public bool CheckValidString(string s) {
        int minOpen = 0;
        int maxOpen = 0;
        for (int i = 0; i < s.Length; i++) {
            char ch = s[i];
            if (ch == '(') {
                minOpen++;
                maxOpen++;
            } else if (ch == ')') {
                minOpen--;
                maxOpen--;
            } else {
                minOpen--;
                maxOpen++;
            }
            if (maxOpen < 0) {
                return false;
            }
            if (minOpen < 0) {
                minOpen = 0;
            }
        }
        return minOpen == 0;
    }
}