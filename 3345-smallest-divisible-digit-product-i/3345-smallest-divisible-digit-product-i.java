class Solution {
    public int smallestNumber(int n, int t) {
        while (true){
            int n1=n;
            int prd=1;
            while (n1>0){
                int digit=n1%10;
                prd*=digit;
                n1/=10;
            }
            if (prd%t==0){
                return n;
            }
            n++;
        }
    }
}