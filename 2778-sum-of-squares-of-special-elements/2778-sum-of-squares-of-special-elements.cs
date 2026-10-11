public class Solution {
    public int SumOfSquares(int[] nums) {
        int summ=0;
        int n=nums.Length;
        for (int i=1;i<=n;i++){
            if (n%i==0){
                summ+=nums[i-1]*nums[i-1];
            }
        }
        return summ;
    }
}