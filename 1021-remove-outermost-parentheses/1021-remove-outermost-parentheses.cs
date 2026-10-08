public class Solution {
    public string RemoveOuterParentheses(string s) {
        StringBuilder sb=new StringBuilder();
        int depth=0;
        foreach (char ch in s){
            if (ch=='('){
                if (depth>0){
                    sb.Append(ch);
                }
                depth++;
            }
            else{
                depth--;
                if (depth>0){
                    sb.Append(ch);
                }
            }
        }
        return sb.ToString();
    }
}