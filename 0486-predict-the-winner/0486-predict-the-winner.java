class Solution {
    public boolean predictTheWinner(int[] nums) {
        int n=nums.length;
        Integer[][] memo=new Integer[n][n];
        return get_diff(nums,memo,0,n-1)>=0;
    }
    private int get_diff(int[] nums,Integer[][] memo,int left,int right){
        if (left==right){return nums[left];}
        if (memo[left][right]!=null){return memo[left][right];}
        int pleft=nums[left]-get_diff(nums,memo,left+1,right);
        int pright=nums[right]-get_diff(nums,memo,left,right-1);
        memo[left][right]=Math.max(pleft,pright);
        return memo[left][right];
    }
}