class Solution {
    public long sumAndMultiply(int n){
        if (n==0){return 0;}
        String s=String.valueOf(n);
        StringBuilder st=new StringBuilder();
        long sum=0;
        for (char i: s.toCharArray()){
            if (i!='0'){
                st.append(i);
                sum+=(i-'0');
            }
        }
        long x=Long.parseLong(st.toString());
        return x*sum;
    }
}