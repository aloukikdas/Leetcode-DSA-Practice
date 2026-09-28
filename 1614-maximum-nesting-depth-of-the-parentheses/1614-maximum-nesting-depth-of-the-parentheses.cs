public class Solution {
    public int MaxDepth(string s) {
        int curr=0;
        int maxx=0;
        foreach(char ch in s){
            if (ch=='('){
                curr++;
                if (curr>maxx){
                    maxx=curr;
                }
            }
            else if(ch==')'){
                curr--;
            }
        }
        return maxx;
    }
}