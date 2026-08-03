class Solution {
    public int climbStairs(int n) {
        if (n<=2){
            return n;
        }
        int one_b=2;
        int two_b=1;
        for (int i=3;i<=n;i++){
            int curr=one_b+two_b;
            two_b=one_b;
            one_b=curr;
        }
        return one_b;
    }
}