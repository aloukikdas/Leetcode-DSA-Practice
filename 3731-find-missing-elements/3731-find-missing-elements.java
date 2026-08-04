class Solution {
    public List<Integer> findMissingElements(int[] nums) {
        List<Integer> ans=new ArrayList<>();
        if (nums.length==0 || nums==null){return ans;}
        int MAX=nums[0];
        int MIN=nums[0];
        HashSet<Integer> set=new HashSet<>();
        for (int num:nums){
            if (num<MIN){MIN=num;}
            if (num>MAX){MAX=num;}
            set.add(num);
        }
        for (int i=MIN+1;i<MAX;i++){
            if (!set.contains(i)){
                ans.add(i);
            }
        }
        return ans;
    }
}