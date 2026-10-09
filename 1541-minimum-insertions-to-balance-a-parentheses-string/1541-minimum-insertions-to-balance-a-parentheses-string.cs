public class Solution {
    public int MinInsertions(string s) {
        int res=0;
        int right=0;
        foreach (char ch in s){
            if (ch=='('){
                if (right%2==1){
                    right--;
                    res++;
                }
                right+=2;
            }
            else{
                right--;
                if (right<0){
                    res++;
                    right+=2;
                }
            }
        }
        return res+right;
    }
}