class Solution {
    public int longestValidParentheses(String s) {
        Stack<Integer> stack=new Stack<>();
        stack.push(-1);
        int max_len=0;
        for (int i=0;i<s.length();i++){
            if (s.charAt(i)=='('){
                stack.push(i);
            }
            else{
                stack.pop();
                if (stack.isEmpty()){
                    stack.push(i);
                }
                else{
                    int curr_len=i-stack.peek();
                    max_len=Math.max(curr_len,max_len);
                }
            }
        }
        return max_len;
    }
}