class Solution {
    public String smallestSubsequence(String s) {
        int[] lastIndex = new int[26];
        for (int i = 0; i < s.length(); i++) {
            lastIndex[s.charAt(i) - 'a'] = i;
        }
        boolean[] inStack = new boolean[26];
        StringBuilder stack = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char currentChar = s.charAt(i);
            int charIdx = currentChar - 'a';
            if (inStack[charIdx]) {
                continue;
            }
            while (stack.length() > 0) {
                char topChar = stack.charAt(stack.length() - 1);
                if (currentChar < topChar && lastIndex[topChar - 'a'] > i) {
                    stack.deleteCharAt(stack.length() - 1);
                    inStack[topChar - 'a'] = false;
                } else {
                    break;
                }
            }
            stack.append(currentChar);
            inStack[charIdx] = true;
        }
        return stack.toString();
    }
}