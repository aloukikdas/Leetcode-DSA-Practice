class Solution {
    public int numDecodings(String s) {
        if (s==null || s.charAt(0)=='0' || s.length()==0){
            return 0;
        }
        int p1=1;
        int p2=1;
        for (int i=1;i<s.length();i++){
            int curr=0;
            if (s.charAt(i)!='0'){
                curr+=p1;
            }
            int two_d=(s.charAt(i-1)-'0')*10+(s.charAt(i)-'0');
            if (two_d>=10 && two_d<=26){
                curr+=p2;
            }
            p2=p1;
            p1=curr;
        }
        return p1;
    }
}