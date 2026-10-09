class Solution {
    public int minInsertions(String s) {
        int res=0;
        int right=0;
        for (int i=0;i<s.length();i++){
            char ch=s.charAt(i);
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