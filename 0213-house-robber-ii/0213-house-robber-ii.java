class Solution {
    public int rob(int[] nums) {
        int n=nums.length;
        if (nums==null || n==0){return 0;}
        if (n==1){return nums[0];}
        return Math.max(robLinear(nums,0,n-2),robLinear(nums,1,n-1));
    }
    private int robLinear(int[] nums,int start,int end){
        int r1=0;
        int r2=0;
        for (int i=start;i<=end;i++){
            int curr=Math.max(r1,r2+nums[i]);
            r2=r1;
            r1=curr;
        }
        return r1;
    }
}