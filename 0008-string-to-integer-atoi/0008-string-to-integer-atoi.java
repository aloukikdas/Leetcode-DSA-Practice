class Solution {
    public int myAtoi(String s) {
        int n=s.length();
        int i=0;
        while (i<n && s.charAt(i)==' '){
            i++;
        }
        if (i==n) return 0;
        int sign=1;
        if (s.charAt(i)=='-'){
            sign=-1;
            i++;
        }
        else if (s.charAt(i)=='+'){
            i++;
        }
        int res=0;
        int limit= Integer.MAX_VALUE/10;
        while (i<n && Character.isDigit(s.charAt(i))){
            int digit=s.charAt(i)-'0';
            if (res>limit || (res==limit && digit>7)){
                if (sign==1){return Integer.MAX_VALUE;}
                else{return Integer.MIN_VALUE;}
            }
            res=(res*10)+digit;
            i++;
        }
        return res*sign;
    }
}