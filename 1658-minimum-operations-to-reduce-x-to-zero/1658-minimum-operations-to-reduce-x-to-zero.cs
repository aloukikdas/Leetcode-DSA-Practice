public class Solution {
    public int MinOperations(int[] nums, int x) {
        int total=0;
        foreach (int n in nums){
            total+=n;
        }
        int target=total-x;
        if (target<0){return -1;}
        if (target==0){return nums.Length;}
        int maxlen=-1;
        int winSum=0;
        int left=0;
        for (int right=0;right<nums.Length;right++){
            winSum+=nums[right];
            while (winSum>target && left<=right){
                winSum-=nums[left];
                left++;
            }
            if (winSum==target){
                maxlen=Math.Max(maxlen,right-left+1);
            }
        }
        return maxlen==-1? -1:nums.Length-maxlen;
    }
}