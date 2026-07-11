class Solution {
    public int threeSumClosest(int[] nums, int target) {
        Arrays.sort(nums);
        int ans=nums[0]+nums[1]+nums[2];
        for (int i=0;i<(nums.length-2);i++){
            int l=i+1;
            int r=nums.length-1;
            while (l<r){
                int curr=nums[i]+nums[l]+nums[r];
                if (Math.abs(target-curr)<Math.abs(target-ans)){
                    ans=curr;
                }
                if (curr<target){l++;}
                else if (curr>target){r--;}
                else{return curr;}
            }
        }
        return ans;
    }
}