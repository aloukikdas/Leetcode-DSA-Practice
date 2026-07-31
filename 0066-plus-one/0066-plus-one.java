class Solution {
    public int[] plusOne(int[] digits) {
        int n=digits.length;
        for (int i=n-1;i>-1;i--){
            if (digits[i]<9){
                digits[i]+=1;
                return digits;
            }
            digits[i]=0;
        }
        int[] d=new int[n+1];
        d[0]=1;
        return d;
    }
}