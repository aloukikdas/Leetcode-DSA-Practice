class Solution {
    public boolean canJump(int[] nums) {
        int far=0;
        int last=nums.length-1;
        for (int i=0;i<nums.length;i++){
            if (i>far){
                return false;
            }
            if (i+nums[i]>far){
                far=i+nums[i];
            }
            if (far>=last){
                return true;
            }
        }
        return true;
    }
}