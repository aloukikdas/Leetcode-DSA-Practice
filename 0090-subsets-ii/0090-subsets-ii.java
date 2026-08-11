class Solution {
    public List<List<Integer>> subsetsWithDup(int[] nums) {
        List<List<Integer>> ans=new ArrayList<>();
        Arrays.sort(nums);
        backtrack(0,new ArrayList<>(),ans,nums);
        return ans;
    }
    private void backtrack(int start,List<Integer> curr_path,List<List<Integer>> ans, int[] nums){
        ans.add(new ArrayList<>(curr_path));
        for (int i=start;i<nums.length;i++){
            if (i>start && nums[i]==nums[i-1]){
                continue;
            }
            curr_path.add(nums[i]);
            backtrack(i+1,curr_path,ans,nums);
            curr_path.remove(curr_path.size()-1);
        }
    }
}