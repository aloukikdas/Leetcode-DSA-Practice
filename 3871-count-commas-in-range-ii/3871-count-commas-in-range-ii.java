class Solution {
    public long countCommas(long n) {
        long ans=0;
        long steps=1000;
        while (n>=steps){
            ans+=n-steps+1;
            steps*=1000;
        }
        return ans;
    }
}