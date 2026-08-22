class Solution {
    public boolean checkDivisibility(int n) {
        int sum=0;
        int prd=1;
        int temp=n;
        while (temp>0){
            int d=temp%10;
            sum+=d;
            prd*=d;
            temp/=10;
        }
        if (n%(sum+prd)==0){return true;}
        else{return false;}
    }
}