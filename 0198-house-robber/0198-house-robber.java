class Solution {
    public int rob(int[] nums) {
        if (nums==null || nums.length==0){return 0;}
        if (nums.length==1){return nums[0];}
        int r1=0;
        int r2=0;
        for (int num:nums){
            int curr=Math.max(r1,r2+num);
            r2=r1;
            r1=curr;
        }
        return r1;
    }
}