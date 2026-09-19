class Solution {
    public int lengthOfLIS(int[] nums) {
        int[] tails=new int[nums.length];
        int size=0;
        for (int n:nums){
            int left=0;
            int right=size;
            while (left<right){
                int mid=left+(right-left)/2;
                if (tails[mid]<n){
                    left=mid+1;
                }
                else{
                    right=mid;
                }
            }
            tails[left]=n;
            if (left==size){
                size++;
            }
        }
        return size;
    }
}